---
title: Area 1 Shared Base - Plan
type: feat
date: 2026-12-26
topic: area-1-shared-base
artifact_contract: ce-unified-plan/v1
product_contract_source: ce-brainstorm
execution: code
---

# Area 1 Shared Base - Plan

## Goal Capsule

- **Objective:** Every fact, quote and review decision has one place and one format, so annotating and the chat can be built separately and still agree.
- **Product authority:** The owner. This file covers area 1 only; the other areas are not active scope.
- **Open blockers:** None.

---

## Product Contract

### Summary

Platform, positions in the frozen texts, the fact model, and the format of the review files.
Every other area builds on these.

<!-- ce-section: work-relationships -->
### Needs

Read the [overview](2026-12-26-1546-feat-sourced-myth-chat-plan.md) in full, and these requirements in other files.
The session for this area can extend the list.

- R31, R32, R33 in [area 2](2026-12-26-1943-feat-area-2-planning-and-monitoring-plan.md): finished paragraphs and flags, which the review files must be able to store.
- R18, R34, R51 in [area 3](2026-12-26-1943-feat-area-3-claude-session-review-plan.md): merged figures, kept decisions and valid approvals, which the review files must be able to store.
- R23 in [area 6](2026-12-26-1943-feat-area-6-tech-design-plan.md): counts, which are computed from the facts.
- R3, R9, R10 in [area 7](2026-12-26-1943-feat-area-7-ui-plan.md): references, trees and comparisons, which the examples below use.

### Key Decisions

- **Review files are the master copy of every decision.** (session-settled: user-approved — chosen over Postgres as master with exported files: tables can change without migrating approvals) Governs R35.
- **Every work has a source type.** (session-settled: user-directed — chosen over dropping this idea from the first concept: it shows what kind of text tells each version) Governs R54.
- **Translators' footnotes become a source of their own, later.** (session-settled: user-directed — chosen over leaving them out, as the first concept did: they name more ancient authors and versions) Governs R55.

### Requirements

**Marks and facts**

- R11. The text of each work is frozen, and every mark and quote stores its position and exact words.
- R12. Marks can be added at any time without changing earlier ones.
- R13. A mark says which figure or place is meant by a name, a pronoun or a description such as "her father" or "Tydeus' son", and facts point to the marks of the figures involved. When the name is elsewhere, the mark also points to the words that identify the figure, even in an earlier paragraph. Pronouns and descriptions are marked only where a fact depends on them.
- R14. Each fact belongs to one of ten kinds with named roles: origin, marriage, killing, transformation, event, membership, place, number, name or epithet, and "other" with its original wording.
- R15. A new kind can be added later and extracted from finished paragraphs without changing earlier approvals.
- R16. An origin can name a child, a father, a mother, what the figure arose from, and how; a tree shows a non-parent origin as an origin.
- R17. An event has a name and one account per work, and each account lists its passages, participants, place and what happened.
- R19. Each fact records the work it was read in and any older author that work cites for it.
- R54. Each work has a source type: narrative poetry (*Iliad*, *Odyssey*, *Metamorphoses*), handbook (*Bibliotheca*), cosmology (*Theogony*) or hymn (*Homeric Hymns*). References and comparisons show the type, and an answer can use it to describe a disagreement, such as "the handbook says X, the poets say Y". The type never decides which version is right, and it describes the work that was read, not an older author that work cites.
- R55. A source that comments on another work can be added later without changing existing texts, marks or approvals. A fact read in a translator's footnote is credited to that translator and to any ancient author the note cites, never to the work the note is about.
- R20. Each fact is stored once, and trees, counts and conflicts are computed from the facts.
- R21. A conflict is two different answers to the same question; naming different parents in different roles, or saying less than another source, is not a conflict.

**Numbers**

- R22. A number stated in a text is stored with its unit and quote, and an age is tied to the event it belongs to.

**Review**

- R35. Every decision is saved in a structured text file in the repository, one per paragraph, and the database can be rebuilt from these files at any time.

**Access and operation**

- R43. Everything runs on the owner's Mac, and models and database stay replaceable so it can go online later.

### Key Flows

- F5. Add a kind of fact
  - **Trigger:** The owner sees a category worth annotating that has no kind yet.
  - **Actors:** A1, A2, A5
  - **Steps:** The kind and its roles are defined. Finished paragraphs are extracted again for that kind only and reviewed.
  - **Outcome:** Counts for the new kind start as incomplete and fill up, and earlier approvals are unchanged.
  - **Covered by:** R15, R23, R34

### Acceptance Examples

- AE1. **Covers R3, R9, R13, R16, R21.** Conflicting origins
  - **When** the owner asks how Aphrodite came to be,
  - **Then** the answer gives two versions. In one she arose from foam (*Theogony* 176: "a white foam spread around them from the immortal flesh, and in it there grew a maiden"; Ovid 4.581: "my birth was from the white foam of thy sea"). In the other she has parents (Apollodorus 1.3.1: Zeus, by Dione). The *Iliad* names both, with a separate reference for each: Zeus in 5.311 ("the daughter of Zeus, Aphrodite") and Dione in 5.363 ("her mother Dione"). Ovid appears in both versions, but supports only the father in this one: "But Jove, her father, cautioned her" (15.807), with a note that "her" is Aphrodite, named "Cytherea" in 15.779. Leaving out the mother is not a conflict with Apollodorus. The tree shows foam as an origin. More references that support either version are also correct.
- AE2. **Covers R10, R19, R22.** One passage citing older authors
  - **When** the owner asks how many children Niobe had,
  - **Then** Apollodorus 3.5.6 yields four attributed numbers: his own seven sons and seven daughters, Hesiod's ten and ten, Herodorus's two and three, and Homer's six and six. The *Iliad*'s own "six daughters and six lusty sons" is shown next to the number Apollodorus gives for Homer.
- AE5. **Covers R21, R22.** Two ages that do not conflict
  - **When** the owner asks how old Achilles was,
  - **Then** the answer gives nine, when Calchas made his declaration about Troy (Apollodorus 3.13.8), and fifteen, as admiral of the fleet (E.3.16), and does not call them a conflict.
- AE9. **Covers R17, R18.** One event in three works
  - **When** the owner asks about the Calydonian boar hunt,
  - **Then** the accounts in Apollodorus 1.8.2–1.8.3, *Iliad* 9.529 onwards and Ovid 8.262 onwards appear side by side, and both of Apollodorus's versions of Meleager's death are shown.
- AE19. **Covers R10, R19, R54.** Source types in a comparison
  - **When** an answer compares the versions of Aphrodite's origin,
  - **Then** *Theogony* is labelled cosmology, Apollodorus handbook, and the *Iliad* and Ovid narrative poetry, and no version is called more reliable because of its type.
  - **When** an answer gives Hesiod's number of Niobe's children from Apollodorus 3.5.6,
  - **Then** it is labelled as a handbook citing Hesiod, not as cosmology.

Examples in other files that also cover this area: AE11 in [area 2](2026-12-26-1943-feat-area-2-planning-and-monitoring-plan.md); AE18 in [area 3](2026-12-26-1943-feat-area-3-claude-session-review-plan.md); AE17 in [area 6](2026-12-26-1943-feat-area-6-tech-design-plan.md).

### Outstanding Questions

**Deferred to Planning: technical design, to be settled with the owner one topic at a time**

- Topic 1. Platform: Java, Spring Boot and Spring AI versions, and whether Spring AI is needed at all.
- Topic 2. How positions in a frozen text are addressed, and what happens if a text ever needs a correction. This includes how footnotes will attach to a passage later: *Theogony* and the *Homeric Hymns* still contain the note numbers, while the Apollodorus text has none, so Frazer's notes would need the passage number.
- Topic 3. The fact model: roles for each of the ten kinds, events, older authors, source types, sources that comment on another work, and how a conflict is computed. Two test cases for origins: Aphrodite's foam and her parents are two versions, while Athena leaping from Zeus's head and being his daughter are one story (Apollodorus 1.3.6).
- Topic 4. The format of the review files, permanent IDs, and how a decision reaches both file and database.

### Pitfalls of the First Version

The [overview](2026-12-26-1546-feat-sourced-myth-chat-plan.md) says where the `DEV` and `GAP` numbers and the files named below are.

**Wrong data**

| Pitfall | Evidence | Rule now |
|---|---|---|
| Labels were free text | 180 relation labels and 116 entity types | R14 |
| Some facts had no place in the model | Chaos has no parent, so its place in the lineage could not be stored (GAP-001) | R16 |
| "Conflict" had no definition | 576 approved groups, of which 106 had two or more sources | R21 |

**Corrections that did not hold**

| Pitfall | Evidence | Rule now |
|---|---|---|
| One fact was stored in two tables, and one was not reviewed | 162 rejected claims kept a matching row in the other table (GAP-012) | R20 |
| Fixes stopped at one of several files | 39 wrong rows stayed live (GAP-011) | R35 |
| Facts were loaded through Flyway scripts, which must not change after they run | A separate reseed script was needed, then needed its own fix (DEV-065, DEV-076) | R35 |

**Fragile answers**

| Pitfall | Evidence | Rule now |
|---|---|---|
| Citations were ranges that were too wide or shared | DEV-033, DEV-034 | R3, R11 |

### Sources and Research

- Spring AI: [2.1.0 release](https://spring.io/blog/2026/11/20/spring-ai-2-1-0-GA-available-now/).
