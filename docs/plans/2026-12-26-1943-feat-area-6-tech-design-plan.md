---
title: Area 6 Tech Design - Plan
type: feat
date: 2026-12-26
topic: area-6-tech-design
artifact_contract: ce-unified-plan/v1
product_contract_source: ce-brainstorm
execution: code
---

# Area 6 Tech Design - Plan

## Goal Capsule

- **Objective:** An answer contains only what the texts and approved facts support, and says so when nothing was found.
- **Product authority:** The owner. This file covers area 6 only; the other areas are not active scope.
- **Open blockers:** Topics 1–4 in area 1 are settled first.

---

## Product Contract

### Summary

Lookups, answer steps, search, the chat model and the answer tests.

<!-- ce-section: work-relationships -->
### Needs

Read the [overview](2026-12-26-1546-feat-sourced-myth-chat-plan.md) and [area 1](2026-12-26-1943-feat-area-1-shared-base-plan.md) in full, and these requirements in other files.
The session for this area can extend the list.

- R31, R32, R33 in [area 2](2026-12-26-1943-feat-area-2-planning-and-monitoring-plan.md): complete counts, hidden facts, and wording flags as answer tests.
- R26 in [area 3](2026-12-26-1943-feat-area-3-claude-session-review-plan.md): unclear marks and their candidates.
- R3, R8 in [area 7](2026-12-26-1943-feat-area-7-ui-plan.md): what a reference and a visual need from an answer.
- R40, R42, R44, R45 in the [overview](2026-12-26-1546-feat-sourced-myth-chat-plan.md): this area's part: lookup and chat tools, the search index and answer tests, the API key or local model, and the chat part of the pilot.

### Key Decisions

- **The model chooses from fixed lookups.** (session-settled: user-approved — chosen over model-written SQL: it was the most fragile part of the first version) Governs R5.

### Requirements

**Asking and answering**

- R1. The chat holds a conversation: a follow-up is understood from earlier turns, and its facts are looked up again.
- R2. Every statement in an answer has a reference to the exact words that support it.
- R4. The owner can check a statement and see the passages that support it, the passages that contradict it, or that none was found.
- R5. The chat model picks from a fixed set of lookups and never writes SQL.
- R6. An answer that cites a fact or passage the lookup did not return is never shown.
- R7. When no approved fact answers a question, the chat shows matching passages word for word and does not present them as facts.
- R53. When the owner has reviewed an unclear mark and left it open, the normal mode can quote its passage next to the answer. The candidates are labelled as an unresolved interpretation by the editor, not as something the text says, and never enter factual answers, trees or counts. An unclear mark the owner has not reviewed is shown with candidates only in working mode.
- R50. An answer states each cited fact with the same roles, work and older author as the approved fact, and an answer that changes any of them is never shown.

**Numbers**

- R23. A count is given per source with its full list, and says how complete it is per work and per kind of fact, including how many facts were left open.
- R24. A result worked out by a rule, such as a half-blood having one divine and one mortal parent, links the approved facts it rests on.
- R25. Missing data is reported as missing, never as zero.

**Pilot and tests**

- R46. Test questions are written before the answers exist, some stay hidden until release, and the tests run against a real model.

### Key Flows

- F1. Ask a question
  - **Trigger:** The owner asks a question or a follow-up in the web chat.
  - **Actors:** A1, A4, A5
  - **Steps:** The chat model picks a lookup. The app runs it and returns numbered facts and passages. The chat model writes the answer and names the numbers it used. The app checks the numbers, checks that each statement keeps the roles and source of its fact, attaches quotes and adds a visual.
  - **Outcome:** An answer whose references all open at the right words.
  - **Covered by:** R1, R2, R3, R5, R6, R7, R8, R50, R53

### Acceptance Examples

- AE3. **Covers R4.** Checking a popular belief
  - **When** the owner checks "Achilles was shot in the heel",
  - **Then** the answer says no passage was found in which Achilles is shot in the heel, and shows Apollodorus E.5.3, "shot with an arrow in the ankle by Alexander and Apollo". Passages that use "heel" for something else, such as *Iliad* 22.395 about Hector's feet, are not shown as support.
- AE4. **Covers R1, R2.** Follow-up
  - **Given** the previous question was about Niobe,
  - **When** the owner asks "and her father?",
  - **Then** the answer names Tantalus with its own reference to Apollodorus 3.5.6.
- AE6. **Covers R25.** Missing is not zero
  - **When** the owner asks how many ships came from a place the Catalogue of Ships does not mention,
  - **Then** the answer says no number was found and does not say zero. For the Abantes it says forty, with the quote (*Iliad* 2.536).
- AE7. **Covers R23.** Incomplete count
  - **Given** Apollodorus is finished and the *Odyssey* is not,
  - **When** the owner asks how many nymphs there are,
  - **Then** each work has its own count and list, and the *Odyssey* is marked as not finished.
- AE10. **Covers R6.** Invented reference
  - **When** the chat model cites a number the lookup did not return,
  - **Then** that answer is not shown.
- AE14. **Covers R50.** Reversed relationship with a valid reference
  - **Given** the approved fact that Dione is the mother of Aphrodite (Apollodorus 1.3.1),
  - **When** the chat model writes that Aphrodite is the mother of Dione and cites that fact,
  - **Then** that answer is not shown, although the reference exists and was returned by the lookup.
- AE17. **Covers R13, R23, R26, R31, R53.** An unclear "she"
  - **Given** *Theogony* 295 says "she bare another monster", Echidna, and the passage before it offers both Ceto and Callirrhoe as "she",
  - **When** the owner reviews the passage and leaves "she" open,
  - **Then** the passage can be finished, and its fact about Echidna's mother is not approved.
  - **When** the owner then asks who Echidna's parents were,
  - **Then** the answer gives Tartarus and Earth (Apollodorus 2.1.2). Separately it quotes *Theogony* 295 and labels Ceto and Callirrhoe as unresolved candidates. Neither appears in the tree or in a count.
  - **When** the owner asks the same before reviewing *Theogony* 295,
  - **Then** the normal mode names no candidates.

Examples in other files that also cover this area: AE8 in [area 5](2026-12-26-1943-feat-area-5-review-mode-in-chat-plan.md).

### Dependencies and Assumptions

- Assumption: a chat question costs about $0.0015 with Haiku 5.5, based on 10,000 input and 1,000 output tokens. The pilot will replace this figure.

### Outstanding Questions

**Deferred to Planning: product choices the owner makes later**

- How story answers are presented: a checked summary, quotes only, or quotes first with a summary on request. To be decided on pilot examples.
- Whether past chats are saved.

**Deferred to Planning: technical design, to be settled with the owner one topic at a time**

- Topic 7. The set of lookups, the answer steps, the chat model, and how R50 is enforced. One option is that the app writes relationship statements from the fact's roles, because checking free prose cannot catch every reversal.
  - Answers also have to show what area 1 adds to a fact: possible conflicts, prophecies, lies and denied claims, and what is our own order and has no quote, such as types and the list of heroes.
- Topic 8. Search: a local embedding model combined with keyword search.
- Topic 10 in the overview: the chat part of the pilot, and the test questions.

### Pitfalls of the First Version

The [overview](2026-12-26-1546-feat-sourced-myth-chat-plan.md) says where the `DEV` and `GAP` numbers and the files named below are.

**Fragile answers**

| Pitfall | Evidence | Rule now |
|---|---|---|
| The model wrote SQL | Wrong directions, endless recursion and missing sources (DEV-047, DEV-054, DEV-057, DEV-069) | R5 |
| Source details never reached the model, so it invented citations | DEV-049 | R6 |
| Tests with fake models hid real failures | DEV-049, DEV-050, DEV-054 | R46 |
| A count over missing data returned zero | DEV-026 | R25 |
| Test questions were adjusted to the answers | Expected words and routes were changed to match live output (DEV-048, DEV-062, DEV-063); question 15 in `evaluation/gold-questions.json` still requires "heel" for Achilles' death, which none of the six texts says | R46 |

### Sources and Research

- Claude prices: [pricing page](https://platform.claude.com/docs/en/about-claude/pricing). Haiku 5.5 costs $0.10 per million input tokens and $0.50 per million output tokens for prompts up to 100,000 tokens.
