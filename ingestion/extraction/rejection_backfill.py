"""Stage P5 Track B13: mechanical rejection-reason backfill for existing tier-2 rows.

Exposes **no ``NAME``**, so ``audit/__main__.py``'s ``discover_checks()`` never picks it
up. Like its B-track siblings in ``extraction/`` it is reviewer tooling, not a check.

What it does
------------
Every tier-2 (rejected) row in ``variant_claims_candidates.json`` currently carries
no ``rejection_reason``. This module types all of them mechanically, in one pass,
using two signals that need no human corpus read:

  1. **reversed_direction** -- A14/A15's direction-detection logic applied to tier-2
     rows. Same corpus-search algorithm used by those checks, but without the
     ``REJECTED_TIER`` skip guard that makes them candidates-only detectors; here we
     want to characterise already-rejected rows. Requires the DB corpus (via
     ``load_corpus``), not a corpus .txt file read.

  2. **malformed_subject** -- subject is ``<UNKNOWN>``, ``<none>``, or empty. Pure
     JSON inspection; no corpus needed. (0 such rows are at tier 2 as of B13's
     writing -- the junk-subject rows are still tier 3 and Track C's, per that
     track's exit.)

  3. **unclassified_legacy** -- everything else. The count becomes F5's opening
     balance: the set of rejections the queue must re-open to type properly, because
     those passages have already been closed by prior batches.

After typing, the module also computes the queue-reachability split of the
``unclassified_legacy`` rows -- the same split B9 measures over all tier-2 rows,
but restricted to the unclassified remainder after the mechanically typeable rows
are removed.

Exit criterion (verifiable without the DB)
------------------------------------------
Every tier-2 row carries a ``rejection_reason``::

    python -c "
    import json
    cands = json.load(open('extraction/output/variant_claims_candidates.json'))
    bad = [c for c in cands if c.get('trust_tier') == 2 and not c.get('rejection_reason')]
    print('tier-2 without rejection_reason:', len(bad))
    "
    # Expected: 0
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

from audit.claim_direction import _PARENTAGE_FORMS, load_name_aliases, parse_parent
from audit.drop_accounting import PLACEHOLDER_NAMES
from audit.parentage_direction import _attests, load_aliases, load_corpus
from extraction.claim_evidence import REJECTION_REASONS

OUTPUT_DIR = Path(__file__).resolve().parent / "output"
AUDIT_DIR = Path(__file__).resolve().parent.parent / "audit"

DEFAULT_CLAIMS_PATH = OUTPUT_DIR / "variant_claims_candidates.json"
DEFAULT_PROMOTION_LOG_PATH = AUDIT_DIR / "promotion_log.json"

_REJECTED_TIER = 2
_UNREVIEWED_TIER = 3


# ---------------------------------------------------------------------------
# Kill-direction: A15's detection core, exposed so we can run it on tier-2
# ---------------------------------------------------------------------------

def _parse_killer(claim_value: str, known_names: set[str], name_aliases: dict[str, str]) -> str | None:
    """Parse the killer name out of a ``death`` claim value: 'killed by <killer>'.
    Mirrors ``audit.death_direction.parse_killer`` without importing it at module
    level (that module is not imported by B1-B5 either, keeping the import graph clean)."""
    from audit.death_direction import parse_killer
    return parse_killer(claim_value, known_names, name_aliases)


def _attests_kill(killer: str, victim: str, text: str, aliases: dict[str, set[str]]) -> int:
    """Proxy for ``audit.kill_direction._attests_kill``."""
    from audit.kill_direction import _attests_kill as _ak
    return _ak(killer, victim, text, aliases)


# ---------------------------------------------------------------------------
# Core: identify reversed-direction tier-2 rows
# ---------------------------------------------------------------------------

def _find_reversed_parentage_pairs(
    tier2_claims: list[dict],
    corpus: dict[str, str],
    known_names: set[str],
    name_aliases: dict[str, str],
    spelling_aliases: dict[str, set[str]],
) -> set[tuple[str, str, str]]:
    """(subject, parent, source_id) triples that have reversed-direction evidence in
    the corpus, evaluated over tier-2 rows without the REJECTED_TIER skip A14 uses.

    Mirrors ``audit.claim_direction.find_reversed_claims`` exactly, minus the
    ``if claim.get('trust_tier') == REJECTED_TIER: continue`` guard -- that guard is
    why A14's standard run produces 0 tier-2 findings."""
    from audit.claim_direction import names_self
    seen: set[tuple[str, str, str]] = set()
    result: set[tuple[str, str, str]] = set()
    for claim in tier2_claims:
        if claim.get("claim_type", "").strip().lower() not in _PARENTAGE_FORMS:
            continue
        subject = claim["subject_name"]
        if names_self(claim["claim_value"], subject, name_aliases):
            continue  # self-referential: separate code path in A14 but not reversed_direction
        parent = parse_parent(claim["claim_value"], known_names, name_aliases)
        if parent is None or parent == subject:
            continue
        source_id = claim["source_id"]
        key = (subject, parent, source_id)
        if key in seen:
            continue
        seen.add(key)
        text = corpus.get(source_id)
        if not text:
            continue
        if not _attests(parent, subject, text, spelling_aliases):
            continue
        if _attests(subject, parent, text, spelling_aliases):
            continue  # both directions attested -- ambiguous
        result.add(key)
    return result


def _find_reversed_death_pairs(
    tier2_claims: list[dict],
    corpus: dict[str, str],
    known_names: set[str],
    name_aliases: dict[str, str],
    spelling_aliases: dict[str, set[str]],
) -> set[tuple[str, str, str]]:
    """(subject, killer, source_id) triples that have reversed kill-direction evidence
    in the corpus, evaluated over tier-2 death claims. Mirrors
    ``audit.death_direction.find_bad_death_claims`` without the REJECTED_TIER skip."""
    from audit.death_direction import names_self as death_names_self
    seen: set[tuple[str, str, str]] = set()
    result: set[tuple[str, str, str]] = set()
    for claim in tier2_claims:
        if claim.get("claim_type", "").strip().lower() != "death":
            continue
        subject = claim["subject_name"]
        if death_names_self(claim["claim_value"], subject, name_aliases):
            continue
        killer = _parse_killer(claim["claim_value"], known_names, name_aliases)
        if killer is None or killer == subject:
            continue
        source_id = claim["source_id"]
        key = (subject, killer, source_id)
        if key in seen:
            continue
        seen.add(key)
        text = corpus.get(source_id)
        if not text:
            continue
        if not _attests_kill(subject, killer, text, spelling_aliases):
            continue
        if _attests_kill(killer, subject, text, spelling_aliases):
            continue  # both directions attested
        result.add(key)
    return result


# ---------------------------------------------------------------------------
# Per-row typing
# ---------------------------------------------------------------------------

def _is_reversed_parentage(claim: dict, reversed_pairs: set[tuple[str, str, str]],
                            known_names: set[str], name_aliases: dict[str, str]) -> bool:
    """True when this tier-2 row's (subject, parent, source_id) is in the reversed-pairs set."""
    if claim.get("claim_type", "").strip().lower() not in _PARENTAGE_FORMS:
        return False
    parent = parse_parent(claim["claim_value"], known_names, name_aliases)
    if parent is None:
        return False
    return (claim["subject_name"], parent, claim["source_id"]) in reversed_pairs


def _is_reversed_death(claim: dict, reversed_death_pairs: set[tuple[str, str, str]],
                       known_names: set[str], name_aliases: dict[str, str]) -> bool:
    if claim.get("claim_type", "").strip().lower() != "death":
        return False
    killer = _parse_killer(claim["claim_value"], known_names, name_aliases)
    if killer is None:
        return False
    return (claim["subject_name"], killer, claim["source_id"]) in reversed_death_pairs


def _is_malformed_subject(claim: dict) -> bool:
    return (claim.get("subject_name") or "").strip() in PLACEHOLDER_NAMES or not (claim.get("subject_name") or "").strip()


# ---------------------------------------------------------------------------
# Queue-reachability split (mirrors B9's logic, applied to a filtered subset)
# ---------------------------------------------------------------------------

@dataclass
class ReachabilitySplit:
    passages_total: int = 0
    passages_queue_returns: int = 0
    passages_stranded: int = 0
    rows_queue_returns: int = 0
    rows_stranded: int = 0


def _queue_reachability_split(
    target_rows: list[dict],
    all_claims: list[dict],
) -> ReachabilitySplit:
    """For ``target_rows`` (a subset of tier-2 rows), split into passages that still
    carry tier-3 rows (the queue returns) vs passages that do not (stranded)."""
    tier3_passages: set[tuple[str, str]] = {
        (c["source_id"], c["passage_ref"])
        for c in all_claims
        if c.get("trust_tier") == _UNREVIEWED_TIER
    }
    passage_map: dict[tuple[str, str], list[dict]] = {}
    for c in target_rows:
        key = (c["source_id"], c["passage_ref"])
        passage_map.setdefault(key, []).append(c)

    split = ReachabilitySplit(passages_total=len(passage_map))
    for passage, rows in passage_map.items():
        if passage in tier3_passages:
            split.passages_queue_returns += 1
            split.rows_queue_returns += len(rows)
        else:
            split.passages_stranded += 1
            split.rows_stranded += len(rows)
    return split


# ---------------------------------------------------------------------------
# Main backfill function
# ---------------------------------------------------------------------------

@dataclass
class BackfillResult:
    total_tier2: int = 0
    already_typed: int = 0  # had rejection_reason before this run (idempotent re-runs)
    typed_reversed_direction: int = 0
    typed_malformed_subject: int = 0
    typed_unclassified_legacy: int = 0
    unclassified_split: ReachabilitySplit = field(default_factory=ReachabilitySplit)


def backfill(
    claims_path: Path = DEFAULT_CLAIMS_PATH,
    db_conn: object | None = None,
    dry_run: bool = False,
) -> BackfillResult:
    """Type every tier-2 row with a ``rejection_reason`` and write back to
    ``claims_path``.  Returns the counts for logging.

    ``dry_run=True`` computes the types but does NOT write the file -- useful for
    verifying the counts without mutating state."""
    with open(claims_path, encoding="utf-8") as fh:
        claims: list[dict] = json.load(fh)

    known_names_path = OUTPUT_DIR / "entities_candidates_confirmed_v1.json"
    with open(known_names_path, encoding="utf-8") as fh:
        raw = json.load(fh)
    known_names: set[str] = {e["name"] for e in (raw["entities"] if isinstance(raw, dict) else raw)}

    name_aliases = load_name_aliases(db_conn)
    spelling_aliases: dict[str, set[str]] = {}
    for surface, canonical in name_aliases.items():
        spelling_aliases.setdefault(canonical, set()).add(surface)

    tier2 = [c for c in claims if c.get("trust_tier") == _REJECTED_TIER]
    result = BackfillResult(total_tier2=len(tier2))

    # Already-typed rows: idempotent if B13 re-runs after a partial run.
    untyped = [c for c in tier2 if not c.get("rejection_reason")]
    result.already_typed = len(tier2) - len(untyped)

    # Identify reversed-direction pairs (needs corpus -- DB or None for a DB-less dry-run).
    if db_conn is not None:
        corpus = load_corpus(db_conn)
        db_aliases = load_aliases(db_conn)
        reversed_parentage = _find_reversed_parentage_pairs(
            untyped, corpus, known_names, name_aliases, db_aliases
        )
        reversed_death = _find_reversed_death_pairs(
            untyped, corpus, known_names, name_aliases, db_aliases
        )
    else:
        # Without a DB connection, no corpus-based detection is possible.
        # All rows fall through to unclassified_legacy. This path exists so the
        # module can be imported and tested without a running DB; callers that
        # want full typing must pass a db_conn.
        reversed_parentage = set()
        reversed_death = set()

    # Type each untyped tier-2 row.
    unclassified: list[dict] = []
    for c in untyped:
        if _is_malformed_subject(c):
            c["rejection_reason"] = "malformed_subject"
            result.typed_malformed_subject += 1
        elif _is_reversed_parentage(c, reversed_parentage, known_names, name_aliases):
            c["rejection_reason"] = "reversed_direction"
            result.typed_reversed_direction += 1
        elif _is_reversed_death(c, reversed_death, known_names, name_aliases):
            c["rejection_reason"] = "reversed_direction"
            result.typed_reversed_direction += 1
        else:
            c["rejection_reason"] = "unclassified_legacy"
            result.typed_unclassified_legacy += 1
            unclassified.append(c)

    result.unclassified_split = _queue_reachability_split(unclassified, claims)

    if not dry_run:
        claims_path.write_text(json.dumps(claims, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    return result


# ---------------------------------------------------------------------------
# Promotion-log append
# ---------------------------------------------------------------------------

def record_backfill(result: BackfillResult, path: Path = DEFAULT_PROMOTION_LOG_PATH) -> dict:
    """Append a B13 batch entry to ``promotion_log.json``.

    This is a metadata operation (no rows seeded), so ``keys`` and ``groupCount``
    are empty/0 -- same convention as ``record_key_migration`` in
    ``extraction.claim_evidence`` (G0). The entry exists so F5 has a recorded
    opening balance for the ``unclassified_legacy`` count rather than
    re-deriving it from the file each time."""
    entry = {
        "batchLabel": "p5-track-b13-backfill",
        "date": datetime.now(timezone.utc).isoformat(),
        "keys": [],
        "groupCount": 0,
        "rationale": (
            "Stage P5 Track B13: mechanical rejection-reason backfill for existing "
            "tier-2 rows. reversed_direction typed by A14/A15 detection logic; "
            "malformed_subject by subject-placeholder check; all others "
            "unclassified_legacy (F5's opening balance)."
        ),
        "b13": {
            "total_tier2": result.total_tier2,
            "already_typed_before_run": result.already_typed,
            "typed": {
                "reversed_direction": result.typed_reversed_direction,
                "malformed_subject": result.typed_malformed_subject,
                "unclassified_legacy": result.typed_unclassified_legacy,
            },
            "f5_opening_balance": result.typed_unclassified_legacy + result.already_typed,
            "unclassified_queue_reachability": {
                "passages_total": result.unclassified_split.passages_total,
                "passages_queue_returns": result.unclassified_split.passages_queue_returns,
                "rows_queue_returns": result.unclassified_split.rows_queue_returns,
                "passages_stranded": result.unclassified_split.passages_stranded,
                "rows_stranded": result.unclassified_split.rows_stranded,
            },
        },
    }
    entries = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    entries.append(entry)
    path.write_text(json.dumps(entries, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return entry


# ---------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------

def report(result: BackfillResult) -> str:
    s = result.unclassified_split
    total_typed = result.typed_reversed_direction + result.typed_malformed_subject + result.typed_unclassified_legacy
    lines = [
        "=== B13 rejection-reason backfill ===",
        "",
        f"  tier-2 total:                 {result.total_tier2}",
        f"  already typed (pre-run):      {result.already_typed}",
        f"  typed this run:               {total_typed}",
        "",
        "  breakdown (typed this run):",
        f"    reversed_direction:         {result.typed_reversed_direction}",
        f"    malformed_subject:          {result.typed_malformed_subject}",
        f"    unclassified_legacy:        {result.typed_unclassified_legacy}",
        "",
        f"  F5 opening balance (unclassified_legacy):  "
        f"{result.typed_unclassified_legacy + result.already_typed}",
        "",
        "  Queue-reachability split of unclassified_legacy rows:",
        f"    distinct passages:          {s.passages_total}",
        f"    passages queue returns:     {s.passages_queue_returns}"
        f"  ({s.rows_queue_returns} rows -- typed for free when queue reopens them)",
        f"    passages stranded:          {s.passages_stranded}"
        f"  ({s.rows_stranded} rows -- F5 must spend reads on these)",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def main() -> None:
    import psycopg2
    from audit.cycle_check import _db_dsn

    conn = psycopg2.connect(**_db_dsn())
    try:
        result = backfill(db_conn=conn)
        print(report(result))
        record_backfill(result)
        print("\nPromotion log updated.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
