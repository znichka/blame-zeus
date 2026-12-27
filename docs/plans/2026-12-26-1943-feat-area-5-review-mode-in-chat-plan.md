---
title: Area 5 Review Mode in the Chat UI - Plan
type: feat
date: 2026-12-26
topic: area-5-review-mode-in-chat
artifact_contract: ce-unified-plan/v1
product_contract_source: ce-brainstorm
execution: code
---

# Area 5 Review Mode in the Chat UI - Plan

## Goal Capsule

- **Objective:** While asking questions, the owner can see what is wrong or missing in the annotations and fix it on the spot.
- **Product authority:** The owner. This file covers area 5 only; the other areas are not active scope.
- **Open blockers:** A proof of concept of areas 6 and 7, and the tools from area 3.

---

## Product Contract

### Summary

A hidden or temporary debug mode in the chat, in which annotations can be fixed.
It starts from the "working mode" requirements below.

<!-- ce-section: work-relationships -->
### Needs

Read the [overview](2026-12-26-1546-feat-sourced-myth-chat-plan.md) and [area 1](2026-12-26-1943-feat-area-1-shared-base-plan.md) in full, and these requirements in other files.
The session for this area can extend the list.

- R31, R32, R33 in [area 2](2026-12-26-1943-feat-area-2-planning-and-monitoring-plan.md): the review queue and flags.
- R18, R29, R51, R52, F2 in [area 3](2026-12-26-1943-feat-area-3-claude-session-review-plan.md): the checks and approval rules every fix goes through.
- R7, R53 in [area 6](2026-12-26-1943-feat-area-6-tech-design-plan.md): what the normal mode shows.
- R3, R8, R9, R10 in [area 7](2026-12-26-1943-feat-area-7-ui-plan.md): the chat page this mode is added to.

### Key Decisions

- **Working mode is an additional way to annotate.** (session-settled: user-directed — chosen over the ordered queue alone: asking questions shows what is not covered yet) Governs R36, R37, R38, R39.
- **Review mode is a hidden or temporary debug mode in which annotations can be fixed, and it is built last.** (session-settled: user-directed — chosen over working mode as first described, where fixes happen only in Claude Code: the owner wants to fix annotations in this mode) Governs R36, R39.

### Requirements

**Working mode**

- R36. Working mode is a switch in the chat, off by default and available only on the owner's Mac.
- R37. It also shows unapproved facts with dashed lines and a "not reviewed" label, and counts them separately from approved ones.
- R38. It lists matching passages that have no extracted facts yet.
- R39. Any item it shows can be sent to the front of the review queue, and in Claude Code it can be extracted, corrected and approved in the same conversation.

### Key Flows

- F3. Find and fill a gap
  - **Trigger:** The owner asks a question in working mode and sees unapproved facts or passages without facts.
  - **Actors:** A1, A2, A5
  - **Steps:** The owner sends the paragraph to the front of the queue, or continues in Claude Code. F2 runs for that paragraph. The owner asks again.
  - **Outcome:** The answer now includes the approved facts.
  - **Covered by:** R36, R37, R38, R39

### Acceptance Examples

- AE8. **Covers R7, R37, R38.** Nothing approved yet
  - **Given** a question whose paragraphs are not reviewed,
  - **When** it is asked in the normal mode, **then** only quoted passages appear.
  - **When** it is asked in working mode, **then** unapproved facts appear as "not reviewed", and passages without facts are listed.

### Outstanding Questions

**Resolve Before Planning**

- How R39 changes. It allows corrections and approvals only in Claude Code, while this mode should allow fixes in the chat.
- Whether the owner can also approve in this mode, or only correct.
- Whether the mode is hidden or temporary, and whether the switch in R36 stays.
- Whether "working mode" is renamed in all files.
