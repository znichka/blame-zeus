---
title: Area 2 Planning and Monitoring - Plan
type: feat
date: 2026-12-26
topic: area-2-planning-and-monitoring
artifact_contract: ce-unified-plan/v1
product_contract_source: ce-brainstorm
execution: code
---

# Area 2 Planning and Monitoring - Plan

## Goal Capsule

- **Objective:** The owner always knows what to review next, how much is done, and which findings and errors are still open.
- **Product authority:** The owner. This file covers area 2 only; the other areas are not active scope.
- **Open blockers:** None. This area can run after area 1 or alongside it.

---

## Product Contract

### Summary

The order of review, progress, a backlog for findings, and flags for errors.
The backlog and the meaning of progress are new and have no requirement yet.

<!-- ce-section: work-relationships -->
### Needs

Read the [overview](2026-12-26-1546-feat-sourced-myth-chat-plan.md) and [area 1](2026-12-26-1943-feat-area-1-shared-base-plan.md) in full, and these requirements in other files.
The session for this area can extend the list.

- R30, R51, R52, F2 in [area 3](2026-12-26-1943-feat-area-3-claude-session-review-plan.md): how progress is shown in Claude Code, when a fact returns to proposed, and the checks before a flagged fact returns.

### Requirements

**Review**

- R31. Importance decides which passage comes next, and each opened passage is finished completely, starting with Apollodorus, *Theogony* and the Catalogue of Ships. A passage is finished when the owner has confirmed it, every mark in it is confirmed, rejected or deliberately left open, and every fact is approved, rejected or deliberately left open. It stops being finished when one of its marks or facts returns to proposed, or a fact is flagged.
- R32. The owner can flag a fact from its reference with a note, which hides it from answers, trees and counts until it is fixed, rejected or restored.
- R33. The owner says whether a flag is about the fact or about the wording. A wording flag is kept as a test case for answers and leaves the fact approved and visible. When the owner is unsure, the flag counts as being about the fact.

### Key Flows

- F4. Report a mistake
  - **Trigger:** The owner sees something wrong in an answer, flags its reference, and says whether the fact or the wording is wrong.
  - **Actors:** A1, A2, A5
  - **Steps, fact is wrong or the owner is unsure:** The fact disappears from results. In Claude Code the owner opens the flagged list, reads the passage and the note, and fixes, rejects or restores the fact. A fix is checked and confirmed as in F2. A restored fact returns to results only if the code checks pass; otherwise it stays hidden, and the owner can correct it, reject it, or fix the fact it clashes with and restore it again.
  - **Steps, wording is wrong:** The fact stays approved and visible. The question, the answer and the note are kept as a test case for answers.
  - **Outcome:** One correction changes every answer, tree and count that used the fact, and a wording mistake never hides a correct fact.
  - **Covered by:** R20, R32, R33, R52

### Acceptance Examples

- AE11. **Covers R20, R32.** Flagged fact
  - **Given** a flagged parentage fact,
  - **When** the owner opens a tree or count that used it,
  - **Then** the fact is absent from both until it is fixed or restored.
- AE16. **Covers R33.** Wrong wording, correct fact
  - **Given** an approved fact that an answer words badly,
  - **When** the owner flags the wording,
  - **Then** the fact stays in answers, trees and counts, and the question is kept as a test case.

Examples in other files that also cover this area: AE18 in [area 3](2026-12-26-1943-feat-area-3-claude-session-review-plan.md); AE17 in [area 6](2026-12-26-1943-feat-area-6-tech-design-plan.md).

### Outstanding Questions

**Resolve Before Planning**

- What a finding is, which types there are, and which states it goes through.
- What progress means and what it shows. R30 only says that the owner can see it in Claude Code.
- What decides importance after the first group named in R31.
- Where the backlog is kept. The texts are frozen, and documents must not hold live counts.

### Pitfalls of the First Version

**Corrections that did not hold**

| Pitfall | Evidence | Rule now |
|---|---|---|
| Everything was extracted before the scope was set | 7,068 of 9,102 claims unreviewed | R31 |

### Sources and Research

- Text size: 3,326 passages in six works. The first group is 386 in Apollodorus, 85 in *Theogony* and 30 in the Greek part of the Catalogue of Ships (*Iliad* 2.484–2.759).
- Why review goes by passage and not by figure: the 20 most mentioned figures appear in 2,367 of the 3,326 passages, so going figure by figure would reopen the same passages repeatedly.
