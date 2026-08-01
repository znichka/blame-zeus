"""Unit tests for extraction.rejection_backfill (B13).

All tests are pure (no DB, no filesystem): claims are constructed inline, and
backfill() is called with db_conn=None (which leaves reversed_direction detection
empty, so all non-placeholder rows become unclassified_legacy -- the expected
no-DB behaviour documented in the module).
"""

from __future__ import annotations

import json
import tempfile
from pathlib import Path

from extraction.rejection_backfill import (
    BackfillResult,
    ReachabilitySplit,
    _is_malformed_subject,
    _is_reversed_death,
    _is_reversed_parentage,
    _queue_reachability_split,
    backfill,
    report,
)


def _claim(
    subject,
    claim_type="parentage",
    value="child of Zeus",
    source_id="test-source",
    trust_tier=2,
    passage_ref="1.1",
    rejection_reason=None,
):
    c = {
        "subject_name": subject,
        "claim_type": claim_type,
        "claim_value": value,
        "source_id": source_id,
        "trust_tier": trust_tier,
        "passage_ref": passage_ref,
    }
    if rejection_reason is not None:
        c["rejection_reason"] = rejection_reason
    return c


# ---------------------------------------------------------------------------
# _is_malformed_subject
# ---------------------------------------------------------------------------

def test_malformed_unknown():
    assert _is_malformed_subject(_claim("<UNKNOWN>"))


def test_malformed_none_bracket():
    assert _is_malformed_subject(_claim("<none>"))


def test_malformed_empty():
    assert _is_malformed_subject(_claim(""))


def test_malformed_whitespace_only():
    assert _is_malformed_subject(_claim("   "))


def test_malformed_none_lower():
    assert _is_malformed_subject(_claim("none"))


def test_not_malformed_normal():
    assert not _is_malformed_subject(_claim("Aphrodite"))


# ---------------------------------------------------------------------------
# _is_reversed_parentage / _is_reversed_death -- with empty detection sets
# ---------------------------------------------------------------------------

def test_reversed_parentage_absent_from_empty_set():
    known = {"Aphrodite", "Zeus"}
    name_aliases: dict[str, str] = {}
    c = _claim("Aphrodite", claim_type="parentage", value="child of Zeus")
    assert not _is_reversed_parentage(c, set(), known, name_aliases)


def test_reversed_parentage_non_parentage_claim():
    known = {"Aphrodite", "Zeus"}
    name_aliases: dict[str, str] = {}
    c = _claim("Aphrodite", claim_type="death", value="killed by Ares", source_id="src")
    pair = ("Aphrodite", "Ares", "src")
    assert not _is_reversed_parentage(c, {pair}, known, name_aliases)


def test_reversed_death_absent_from_empty_set():
    known = {"Achilles", "Paris"}
    name_aliases: dict[str, str] = {}
    c = _claim("Achilles", claim_type="death", value="killed by Paris")
    assert not _is_reversed_death(c, set(), known, name_aliases)


def test_reversed_death_non_death_claim():
    known = {"Achilles", "Paris"}
    name_aliases: dict[str, str] = {}
    c = _claim("Achilles", claim_type="parentage", value="child of Paris", source_id="src")
    pair = ("Achilles", "Paris", "src")
    assert not _is_reversed_death(c, {pair}, known, name_aliases)


# ---------------------------------------------------------------------------
# _queue_reachability_split
# ---------------------------------------------------------------------------

def test_split_empty():
    split = _queue_reachability_split([], [])
    assert split.passages_total == 0
    assert split.passages_queue_returns == 0
    assert split.passages_stranded == 0
    assert split.rows_queue_returns == 0
    assert split.rows_stranded == 0


def test_split_all_stranded():
    tier2 = [_claim("A", source_id="s1", passage_ref="1.1")]
    all_claims = tier2[:]  # no tier-3 rows
    split = _queue_reachability_split(tier2, all_claims)
    assert split.passages_total == 1
    assert split.passages_stranded == 1
    assert split.rows_stranded == 1
    assert split.passages_queue_returns == 0
    assert split.rows_queue_returns == 0


def test_split_queue_returns():
    tier2 = [_claim("A", source_id="s1", passage_ref="1.1")]
    tier3 = [_claim("B", source_id="s1", passage_ref="1.1", trust_tier=3)]
    all_claims = tier2 + tier3
    split = _queue_reachability_split(tier2, all_claims)
    assert split.passages_queue_returns == 1
    assert split.rows_queue_returns == 1
    assert split.passages_stranded == 0


def test_split_mixed():
    tier2_stranded = _claim("A", source_id="s1", passage_ref="1.1")
    tier2_return = _claim("B", source_id="s2", passage_ref="2.1")
    tier3 = _claim("C", source_id="s2", passage_ref="2.1", trust_tier=3)
    all_claims = [tier2_stranded, tier2_return, tier3]
    split = _queue_reachability_split([tier2_stranded, tier2_return], all_claims)
    assert split.passages_total == 2
    assert split.passages_stranded == 1
    assert split.rows_stranded == 1
    assert split.passages_queue_returns == 1
    assert split.rows_queue_returns == 1


def test_split_multiple_rows_per_passage():
    rows = [
        _claim("A", source_id="s1", passage_ref="1.1"),
        _claim("B", source_id="s1", passage_ref="1.1"),
    ]
    all_claims = rows[:]
    split = _queue_reachability_split(rows, all_claims)
    assert split.passages_total == 1
    assert split.rows_stranded == 2
    assert split.passages_stranded == 1


# ---------------------------------------------------------------------------
# backfill -- no-DB path
# ---------------------------------------------------------------------------

def _write_temp_claims(rows: list[dict]) -> Path:
    tmp = tempfile.NamedTemporaryFile(
        mode="w", suffix=".json", delete=False, encoding="utf-8"
    )
    json.dump(rows, tmp, ensure_ascii=False, indent=2)
    tmp.close()
    return Path(tmp.name)


def test_backfill_no_db_all_unclassified_legacy(tmp_path):
    # Without DB, no reversed-direction detection runs; non-malformed tier-2 rows
    # all become unclassified_legacy.
    claims = [
        _claim("Aphrodite", source_id="s1", passage_ref="1.1"),
        _claim("Zeus", source_id="s1", passage_ref="1.2"),
    ]
    path = tmp_path / "candidates.json"
    path.write_text(json.dumps(claims, indent=2), encoding="utf-8")
    result = backfill(claims_path=path, db_conn=None, dry_run=True)
    assert result.total_tier2 == 2
    assert result.typed_unclassified_legacy == 2
    assert result.typed_reversed_direction == 0
    assert result.typed_malformed_subject == 0


def test_backfill_malformed_subject(tmp_path):
    claims = [_claim("<UNKNOWN>"), _claim("Aphrodite")]
    path = tmp_path / "candidates.json"
    path.write_text(json.dumps(claims, indent=2), encoding="utf-8")
    result = backfill(claims_path=path, db_conn=None, dry_run=True)
    assert result.typed_malformed_subject == 1
    assert result.typed_unclassified_legacy == 1


def test_backfill_dry_run_does_not_write(tmp_path):
    claims = [_claim("Aphrodite")]
    path = tmp_path / "candidates.json"
    original = json.dumps(claims, indent=2)
    path.write_text(original, encoding="utf-8")
    backfill(claims_path=path, db_conn=None, dry_run=True)
    assert path.read_text(encoding="utf-8") == original


def test_backfill_wet_run_writes_rejection_reason(tmp_path):
    claims = [_claim("Aphrodite")]
    path = tmp_path / "candidates.json"
    path.write_text(json.dumps(claims, indent=2), encoding="utf-8")
    backfill(claims_path=path, db_conn=None, dry_run=False)
    written = json.loads(path.read_text(encoding="utf-8"))
    assert written[0]["rejection_reason"] == "unclassified_legacy"


def test_backfill_idempotent_already_typed(tmp_path):
    # A row that already has rejection_reason should not be double-counted.
    claims = [_claim("Aphrodite", rejection_reason="not_in_passage")]
    path = tmp_path / "candidates.json"
    path.write_text(json.dumps(claims, indent=2), encoding="utf-8")
    result = backfill(claims_path=path, db_conn=None, dry_run=True)
    assert result.already_typed == 1
    assert result.typed_unclassified_legacy == 0
    assert result.typed_reversed_direction == 0


def test_backfill_ignores_non_tier2(tmp_path):
    claims = [
        _claim("Aphrodite", trust_tier=1),
        _claim("Zeus", trust_tier=3),
    ]
    path = tmp_path / "candidates.json"
    path.write_text(json.dumps(claims, indent=2), encoding="utf-8")
    result = backfill(claims_path=path, db_conn=None, dry_run=True)
    assert result.total_tier2 == 0
    assert result.typed_unclassified_legacy == 0


def test_backfill_tier1_rows_not_written(tmp_path):
    # Tier-1 rows must not gain a rejection_reason field.
    claims = [_claim("Aphrodite", trust_tier=1), _claim("Zeus")]
    path = tmp_path / "candidates.json"
    path.write_text(json.dumps(claims, indent=2), encoding="utf-8")
    backfill(claims_path=path, db_conn=None, dry_run=False)
    written = json.loads(path.read_text(encoding="utf-8"))
    tier1 = [c for c in written if c.get("trust_tier") == 1]
    assert all("rejection_reason" not in c for c in tier1)


# ---------------------------------------------------------------------------
# report
# ---------------------------------------------------------------------------

def test_report_shows_counts():
    result = BackfillResult(
        total_tier2=639,
        already_typed=0,
        typed_reversed_direction=158,
        typed_malformed_subject=0,
        typed_unclassified_legacy=481,
        unclassified_split=ReachabilitySplit(
            passages_total=300,
            passages_queue_returns=250,
            rows_queue_returns=420,
            passages_stranded=50,
            rows_stranded=61,
        ),
    )
    text = report(result)
    assert "B13" in text
    assert "639" in text
    assert "158" in text
    assert "481" in text
    assert "F5 opening balance" in text
    assert "300" in text
