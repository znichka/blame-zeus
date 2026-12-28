---
title: Area 3 Review from a Claude Session - Plan
type: feat
date: 2026-12-26
topic: area-3-claude-session-review
artifact_contract: ce-unified-plan/v1
product_contract_source: ce-brainstorm
execution: code
---

# Area 3 Review from a Claude Session - Plan

## Goal Capsule

- **Objective:** The owner can turn a passage into approved facts in a Claude Code conversation, and nothing is approved without the owner's confirmation.
- **Product authority:** The owner. This file covers area 3 only; the other areas are not active scope.
- **Open blockers:** Topics 1–4 in area 1 are settled first.

---

## Product Contract

### Summary

Extraction, checks and approval, with the MCP and command-line tools behind them.
Areas 4 and 5 reuse these tools.

<!-- ce-section: work-relationships -->
### Needs

Read the [overview](2026-12-26-1546-feat-sourced-myth-chat-plan.md) and [area 1](2026-12-26-1943-feat-area-1-shared-base-plan.md) in full, and these requirements in other files.
The session for this area can extend the list.

- R31, R32, R33 in [area 2](2026-12-26-1943-feat-area-2-planning-and-monitoring-plan.md): when a passage is finished, and flags.
- R2 in [area 6](2026-12-26-1943-feat-area-6-tech-design-plan.md): why every fact needs a quote.
- R40, R42, R44, R45 in the [overview](2026-12-26-1546-feat-sourced-myth-chat-plan.md): this area's part: extraction and review tools, loading and backup, the subscription, and the extraction and checking part of the pilot.

### Key Decisions

- **"Correct" is judged against the English translations.** (session-settled: user-approved — chosen over checking the Greek: the project works with an English corpus) Governs R29.
- **Old approvals are not imported.** (session-settled: user-approved — chosen over importing 1,395 approved claims: they have no quotes) Governs R49.

### Requirements

**Marks and facts**

- R18. The owner decides which accounts describe the same event and which marks refer to the same figure. Before a mark is changed or rejected, or figures are merged or split, the owner sees every approved fact this affects and can approve those facts again in the same confirmation, after the checks in R52.

**Extraction**

- R26. Figures in a passage are identified before its facts, from a list of known figures with "new" and "unsure" allowed, and never from similar spelling alone. A mark that could mean several figures is recorded as unclear with its candidates, and a fact that depends on an unsure or unclear figure cannot be approved.
- R27. A different model checks every proposed fact without seeing the first model's reasoning, and disagreements are shown to the owner.
- R28. Code refuses a fact whose quote is not in the passage or that fits no kind. It holds back facts that make a figure its own ancestor or say the opposite of each other, such as A being both parent and child of B, if the same source says both (area 1, "Said by"). If different sources say them, the owner sees a warning and can approve both, and the app shows them as a conflict. If a figure becomes its own ancestor, the warning shows the quotes and asks first whether the names mean the same figures. Creon is a "son of Menoeceus" (Apollodorus 3.5.8), and another Menoeceus is a "son of Creon" (3.6.7).

**Review**

- R29. A fact becomes approved only when the owner answers a confirmation that lists exactly what will be approved.
- R30. In Claude Code the owner can see a passage with its marks and facts, including who each marked pronoun or description means and where that figure is named, correct, add, reject and approve them, list flagged facts, and see progress.
- R34. Running extraction again never changes a review decision.
- R51. An approval is valid only for the exact content the owner confirmed and for the figure each role finally leads to, and the app verifies this on every load. When either changes without a new confirmation, the fact returns to proposed, however many marks or passages away the change was. An approved fact rests only on confirmed marks: in its roles, its exceptions and "said by", directly or through other marks. If one of them is no longer confirmed, the fact returns to proposed. A mark that points to a rejected mark, directly or through other marks, returns to proposed too. An approval written directly into a review file or the database has no effect.
- R52. A fact the owner corrects or adds goes through the code checks and the checking model again before the confirmation. A failed code check blocks it, while a disagreement from the checking model is shown and the owner decides. The same holds for every fact affected by a changed mark or by merged or split figures: approving many facts again in one confirmation skips no check, and all disagreements are shown first. A fact restored unchanged needs only the code checks: if they pass it is approved again, and if they fail it stays flagged and hidden and the owner sees which facts it clashes with.

**Access and operation**

- R41. A checking model gets only the tools for checking.

**Starting over**

- R49. Old reviewed claims are used only to test extraction, and none is imported as approved.

### Key Flows

- F2. Review a passage
  - **Trigger:** The owner asks Claude Code for the next passage.
  - **Actors:** A1, A2, A3, A5
  - **Steps:** The agent marks the figures and proposes facts. Code and the checking model check them. The owner reads the passage with its marks, facts and disagreements, and says what to change. The agent applies the changes, and code and the checking model check every changed or added fact again. The app shows the final list with any remaining disagreements, and the owner confirms.
  - **Outcome:** The owner has confirmed the passage, every mark is confirmed, rejected or left open, and every fact is approved, rejected or left open, so the passage is finished, and its decisions are saved in its file.
  - **Covered by:** R13, R26, R27, R28, R29, R30, R31, R35, R51, R52

### Acceptance Examples

- AE12. **Covers R34.** Repeated extraction
  - **Given** a rejected fact,
  - **When** its passage is extracted again and the same fact is proposed,
  - **Then** it stays rejected.
- AE13. **Covers R29, R41, R51.** Agents cannot approve
  - **When** the working agent or the checking model tries to approve a fact without the owner's confirmation, through a tool, by editing a review file or by writing to the database,
  - **Then** nothing is approved, and the fact does not appear in the normal mode.
  - **When** the content of an approved fact is changed in its review file without a new confirmation,
  - **Then** the fact is proposed again after the next load.
- AE15. **Covers R28, R52.** Corrected and restored facts are checked again
  - **When** the owner corrects a fact and the new quote is not in the passage,
  - **Then** the fact is not offered for confirmation.
  - **When** the checking model disagrees with a corrected fact that passes the code checks,
  - **Then** the owner sees the disagreement and can still approve the fact.
  - **When** the owner restores a flagged fact that now contradicts a fact of the same source approved in the meantime,
  - **Then** it stays flagged and hidden, and the owner sees the fact it contradicts.
- AE18. **Covers R13, R18, R31, R51, R52.** A changed mark reaches another passage
  - **Given** three approved facts from *Theogony* 306, that "the maid with glancing eyes" is the mother of Orthus, Cerberus and the Hydra, where these words point to the name Echidna in 295,
  - **When** the owner changes which figure the name in 295 refers to,
  - **Then** before anything changes, the app lists the three facts from 306, runs the code checks and the checking model on them with the new figure, and shows every disagreement.
  - **When** the owner confirms the change without approving those facts again,
  - **Then** they return to proposed, and passage 306 is no longer finished.

Examples in other files that also cover this area: AE9 in [area 1](2026-12-26-1943-feat-area-1-shared-base-plan.md); AE17 in [area 6](2026-12-26-1943-feat-area-6-tech-design-plan.md).

### Outstanding Questions

**Deferred to Planning: technical design, to be settled with the owner one topic at a time**

- Topic 5. The MCP tools, and how the owner's confirmation is enforced: no agent or hook can answer it, and R51 holds for files and database. A plain checksum is not enough, because an agent could recompute it.
- Topic 6. The extraction steps in Claude Code, and whether the checking model judges a proposed fact or extracts again from scratch.
- Topic 10 in the overview: the extraction and checking part of the pilot.

### Pitfalls of the First Version

The [overview](2026-12-26-1546-feat-sourced-myth-chat-plan.md) says where the `DEV` and `GAP` numbers and the files named below are.

**Wrong data**

| Pitfall | Evidence | Rule now |
|---|---|---|
| Extraction never asked for a quote, so errors could not be checked | `ingestion/extraction/claim_extractor.py`; a fact could even cite the wrong passage (GAP-008) | R2, R28 |
| Parent and child were swapped | 288 of 639 rejections are typed `reversed_direction` | R14, R27 |
| A name check does not catch swapped roles | Only 28 of 560 rejected parentage claims (5%) lacked one of the names in their passage | R27, R29 |
| People were merged by similar spelling | 35 of 50 sampled merges were wrong (GAP-009, DEV-143) | R26 |
| Minor names in catalogues were attached to famous namesakes | At least 60 of 78 rejections in one batch (DEV-138) | R18, R26 |
| Identity was decided silently, with nothing to review | DEV-139 | R13, R18 |
| Set phrases were read as facts | Homer's praise formula made Zeus the father of Ajax (GAP-007) | R27, R29 |

**Corrections that did not hold**

| Pitfall | Evidence | Rule now |
|---|---|---|
| Extraction overwrote or lost review decisions | DEV-101, DEV-140, DEV-142 | R34 |
| Rejections had no reason, so the correct fact on screen was lost | DEV-150 | R30 |

**Process and technology**

| Pitfall | Evidence | Rule now |
|---|---|---|
| An automatic warning flagged nearly everything | A namesake rule marked 58 of 60 rows in one passage, with 19% precision (DEV-146) | Try a check on reviewed passages before relying on it |
| Long jobs lost their work on failure and paid again | DEV-024, DEV-038 | Save after every passage and never redo finished ones |

### Sources and Research

- Confirmation dialogs from an MCP server: [Claude Code MCP documentation](https://code.claude.com/docs/en/mcp). A hook can answer such a dialog, which design topic 5 must prevent.
- Permission prompts: [Claude Code permission modes](https://code.claude.com/docs/en/permission-modes). Tools matched by an explicit ask rule are not auto-approved in any mode.
