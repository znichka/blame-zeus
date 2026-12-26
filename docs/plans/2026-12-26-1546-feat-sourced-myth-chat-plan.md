---
title: Sourced Myth Chat - Plan
type: feat
date: 2026-12-26
topic: sourced-myth-chat
artifact_contract: ce-unified-plan/v1
product_contract_source: ce-brainstorm
execution: code
---

# Sourced Myth Chat - Plan

## Goal Capsule

- **Objective:** The owner can ask anything about the myths in six ancient works and trust every fact in the answer, because each one opens at the exact words it came from.
- **Means:** A from-scratch rewrite of `blame-zeus` in Java: a frozen, gradually annotated text, a catalogue of approved facts, and a chat on top.
- **Product authority:** The owner decides scope, approves every fact, and settles the technical design together with the agent.
- **Open blockers:** None.

---

## Product Contract

### Summary

A chat with follow-up questions over six ancient works.
Its answers come with a tree, graph, table or side-by-side comparison when one fits, and every statement opens the exact words in the source.
Behind it is a frozen, gradually annotated text with a catalogue of facts the owner approved.

### Problem Frame

The first version (`docs/CONCEPT.md` on the branch `v1`) set out to show where ancient sources disagree and to attribute each version to its text.
Its data could not be trusted.
Extraction never asked for a quote, merged people whose names look alike, and stored the same fact in two tables of which only one was reviewed.
In the reviewed part of the claims, 639 were rejected, and 581 of those were about who is whose child.

Fixing errors cost more than building the product.
A correction in one file did not reach the others, so audit checks were added to find what had been missed: 16 checks and 285,000 words of documentation.
Of 9,102 extracted claims, 7,068 were never reviewed.
The answer score of 23 out of 25 is not reliable either, because test questions had been adjusted to match the system's answers.

### Key Decisions

- **Annotate first, build the fact catalogue on top, and work from important to obscure.** Identity is settled in the text before facts depend on it. (session-settled: user-directed — chosen over a catalogue without annotation, a fully annotated edition, and extraction on demand: marks can be added gradually) Governs R12, R13, R14, R31.
- **A chat is the main screen.** (session-settled: user-directed — chosen over an explore-first browser: the owner wants to ask and get an answer, a visual and references) Governs R1, R8.
- **The normal mode shows only approved facts.** (session-settled: user-directed — chosen over marking unreviewed facts in the normal view: everything shown should be correct and linked to its source) Governs R7, R29, R53.
- **Working mode is an additional way to annotate.** (session-settled: user-directed — chosen over the ordered queue alone: asking questions shows what is not covered yet) Governs R36, R37, R38, R39.
- **The owner reviews everything, in stages.** (session-settled: user-directed — chosen over reviewing risky facts plus samples: samples would let wrong facts through) Governs R29, R31.
- **Review happens in Claude Code.** (session-settled: user-directed — chosen over a review page in the web app: a conversation is more flexible) Governs R30.
- **Extraction, checking and review use the Claude subscription.** (session-settled: user-directed — chosen over paid API calls for this work: lower cost) Governs R44.
- **MCP access is part of the first version.** (session-settled: user-directed — chosen over adding it later: it makes testing easier) Governs R40.
- **The model chooses from fixed lookups.** (session-settled: user-approved — chosen over model-written SQL: it was the most fragile part of the first version) Governs R5.
- **Review files are the master copy of every decision.** (session-settled: user-approved — chosen over Postgres as master with exported files: tables can change without migrating approvals) Governs R35.
- **"Correct" is judged against the English translations.** (session-settled: user-approved — chosen over checking the Greek: the project works with an English corpus) Governs R29.
- **No login.** (session-settled: user-approved — chosen over accounts: they would only be needed for stored chats, which are undecided)
- **Old approvals are not imported.** (session-settled: user-approved — chosen over importing 1,395 approved claims: they have no quotes) Governs R49.
- **Every work has a source type.** (session-settled: user-directed — chosen over dropping this idea from the first concept: it shows what kind of text tells each version) Governs R54.
- **Translators' footnotes become a source of their own, later.** (session-settled: user-directed — chosen over leaving them out, as the first concept did: they name more ancient authors and versions) Governs R55.

### Actors

- A1. **Owner:** asks questions, reviews, and is the only one who can approve.
- A2. **Working agent:** Claude Code, which extracts marks and facts and applies the owner's review comments.
- A3. **Checking model:** another Claude model or Codex, which judges extracted facts and cannot approve.
- A4. **Chat model:** picks lookups and writes answers in the web chat.
- A5. **App:** holds the text, marks, facts and review decisions, runs lookups, and enforces the rules.

### How the Parts Connect

```mermaid
flowchart TB
  T[Six frozen texts] --> M[Marks: who and where]
  M --> P[Proposed facts with quotes]
  P --> C[Checks by code and a second model]
  C --> R[Owner review in Claude Code]
  R --> F[Review files in the repository]
  F --> D[Database]
  D --> L[Fixed lookups]
  T --> L
  L --> W[Web chat]
  L --> X[MCP tools]
```

The review files are the only place where a decision is recorded.
The database, lookups, trees and counts are all derived from the files and the texts.

### Requirements

**Asking and answering**

- R1. The chat holds a conversation: a follow-up is understood from earlier turns, and its facts are looked up again.
- R2. Every statement in an answer has a reference to the exact words that support it.
- R3. Hovering a reference shows the quote, work and passage, and clicking it opens the full text in a separate tab at the highlighted words. The quote is always word for word; when it uses a pronoun or a description, a separate note says who is meant and where that figure is named.
- R4. The owner can check a statement and see the passages that support it, the passages that contradict it, or that none was found.
- R5. The chat model picks from a fixed set of lookups and never writes SQL.
- R6. An answer that cites a fact or passage the lookup did not return is never shown.
- R7. When no approved fact answers a question, the chat shows matching passages word for word and does not present them as facts.
- R53. When the owner has reviewed an unclear reference and left it open, the normal mode can quote its passage next to the answer. The candidates are labelled as an unresolved interpretation by the editor, not as something the text says, and never enter factual answers, trees or counts. An unclear reference the owner has not reviewed is shown with candidates only in working mode.
- R50. An answer states each cited fact with the same roles, work and older author as the approved fact, and an answer that changes any of them is never shown.

**Visuals**

- R8. The type of result decides the visual: ancestry gives a tree, relations give a graph, ship lists give a table, and other results give none.
- R9. A tree or graph draws every version at once, with one line style per source and a filter by source.
- R10. Differing events and numbers are compared side by side with their quotes.

**Marks and facts**

- R11. The text of each work is frozen, and every mark and quote stores its position and exact words.
- R12. Marks can be added at any time without changing earlier ones.
- R13. A mark says which figure or place is meant by a name, a pronoun or a description such as "her father" or "Tydeus' son", and facts point to the marks of the figures involved. When the name is elsewhere, the mark also points to the words that identify the figure, even in an earlier paragraph. Pronouns and descriptions are marked only where a fact depends on them.
- R14. Each fact belongs to one of ten kinds with named roles: origin, marriage, killing, transformation, event, membership, place, number, name or epithet, and "other" with its original wording.
- R15. A new kind can be added later and extracted from finished paragraphs without changing earlier approvals.
- R16. An origin can name a child, a father, a mother, what the figure arose from, and how; a tree shows a non-parent origin as an origin.
- R17. An event has a name and one account per work, and each account lists its passages, participants, place and what happened.
- R18. The owner decides which accounts describe the same event and which marks refer to the same figure. Before a mark is changed, or figures are merged or split, the owner sees every approved fact this affects and can approve those facts again in the same confirmation, after the checks in R52.
- R19. Each fact records the work it was read in and any older author that work cites for it.
- R54. Each work has a source type: narrative poetry (*Iliad*, *Odyssey*, *Metamorphoses*), handbook (*Bibliotheca*), cosmology (*Theogony*) or hymn (*Homeric Hymns*). References and comparisons show the type, and an answer can use it to describe a disagreement, such as "the handbook says X, the poets say Y". The type never decides which version is right, and it describes the work that was read, not an older author that work cites.
- R55. A source that comments on another work can be added later without changing existing texts, marks or approvals. A fact read in a translator's footnote is credited to that translator and to any ancient author the note cites, never to the work the note is about.
- R20. Each fact is stored once, and trees, counts and conflicts are computed from the facts.
- R21. A conflict is two different answers to the same question; naming different parents in different roles, or saying less than another source, is not a conflict.

**Numbers**

- R22. A number stated in a text is stored with its unit and quote, and an age is tied to the event it belongs to.
- R23. A count is given per source with its full list, and says how complete it is per work and per kind of fact, including how many facts were left open.
- R24. A result worked out by a rule, such as a half-blood having one divine and one mortal parent, links the approved facts it rests on.
- R25. Missing data is reported as missing, never as zero.

**Extraction**

- R26. Figures in a section are identified before its facts, from a list of known figures with "new" and "unsure" allowed, and never from similar spelling alone. A reference that could mean several figures is recorded as unclear with its candidates, and a fact that depends on an unsure or unclear figure cannot be approved.
- R27. A different model checks every proposed fact without seeing the first model's reasoning, and disagreements are shown to the owner.
- R28. Code refuses a fact whose quote is not in the paragraph or that fits no kind, and holds back facts that make a figure its own ancestor or say the opposite of each other, such as A being both parent and child of B.

**Review**

- R29. A fact becomes approved only when the owner answers a confirmation that lists exactly what will be approved.
- R30. In Claude Code the owner can see a paragraph with its marks and facts, including who each marked pronoun or description means and where that figure is named, correct, add, reject and approve them, list flagged facts, and see progress.
- R31. Importance decides which paragraph comes next, and each opened paragraph is finished completely, starting with Apollodorus, *Theogony* and the Catalogue of Ships. A paragraph is finished when the owner has approved, rejected or deliberately left open every fact in it, and it stops being finished when one of its facts returns to proposed or is flagged.
- R32. The owner can flag a fact from its reference with a note, which hides it from answers, trees and counts until it is fixed, rejected or restored.
- R33. The owner says whether a flag is about the fact or about the wording. A wording flag is kept as a test case for answers and leaves the fact approved and visible. When the owner is unsure, the flag counts as being about the fact.
- R34. Running extraction again never changes a review decision.
- R35. Every decision is saved in a structured text file in the repository, one per paragraph, and the database can be rebuilt from these files at any time.
- R51. An approval is valid only for the exact content the owner confirmed and for the figure each role finally leads to, and the app verifies this on every load. When either changes without a new confirmation, the fact returns to proposed, however many marks or paragraphs away the change was. An approval written directly into a review file or the database has no effect.
- R52. A fact the owner corrects or adds goes through the code checks and the checking model again before the confirmation. A failed code check blocks it, while a disagreement from the checking model is shown and the owner decides. The same holds for every fact affected by a changed mark or by merged or split figures: approving many facts again in one confirmation skips no check, and all disagreements are shown first. A fact restored unchanged needs only the code checks: if they pass it is approved again, and if they fail it stays flagged and hidden and the owner sees which facts it clashes with.

**Working mode**

- R36. Working mode is a switch in the chat, off by default and available only on the owner's Mac.
- R37. It also shows unapproved facts with dashed lines and a "not reviewed" label, and counts them separately from approved ones.
- R38. It lists matching passages that have no extracted facts yet.
- R39. Any item it shows can be sent to the front of the review queue, and in Claude Code it can be extracted, corrected and approved in the same conversation.

**Access and operation**

- R40. MCP tools let Claude Code look things up, ask the full chat a question, and extract and review.
- R41. A checking model gets only the tools for checking.
- R42. A command-line tool loads the texts, builds the search index, backs up and restores, and runs the answer tests.
- R43. Everything runs on the owner's Mac, and models and database stay replaceable so it can go online later.
- R44. Extraction, checking and review run on the owner's subscriptions, and the web chat uses an API key or a local model.

**Pilot and tests**

- R45. A pilot of about 40 paragraphs compares models for extraction, checking and chat before other parts are built on them, and measures how much of the subscription limit a paragraph uses.
- R46. Test questions are written before the answers exist, some stay hidden until release, and the tests run against a real model.

**Starting over**

- R47. The repository keeps its name, the first version stays on the branch `v1`, and one new commit removes it from the main branch.
- R48. The six cleaned texts are stored in the repository, in `texts/`.
- R49. Old reviewed claims are used only to test extraction, and none is imported as approved.

### Life of a Fact

```mermaid
stateDiagram-v2
  [*] --> Proposed: extracted with a quote
  Proposed --> HeldBack: code finds a problem
  HeldBack --> Proposed: corrected and checked again
  Proposed --> Proposed: corrected and checked again
  HeldBack --> Rejected: owner rejects
  Proposed --> Approved: owner confirms
  Proposed --> Rejected: owner rejects
  Proposed --> LeftOpen: owner leaves an unclear reference open
  LeftOpen --> Proposed: reference resolved
  Approved --> Flagged: owner flags it
  Approved --> Proposed: content or figure changed without confirmation
  Flagged --> Proposed: corrected and checked again
  Flagged --> Approved: restored unchanged, code checks pass
  Flagged --> Flagged: restored unchanged, code checks fail
  Flagged --> Rejected: owner rejects
```

Only approved facts appear in the normal mode.
A fact left open is never shown as a fact; its passage can be quoted as R53 describes.
Proposed facts appear in working mode, labelled as R37 describes.

### Key Flows

- F1. Ask a question
  - **Trigger:** The owner asks a question or a follow-up in the web chat.
  - **Actors:** A1, A4, A5
  - **Steps:** The chat model picks a lookup. The app runs it and returns numbered facts and passages. The chat model writes the answer and names the numbers it used. The app checks the numbers, checks that each statement keeps the roles and source of its fact, attaches quotes and adds a visual.
  - **Outcome:** An answer whose references all open at the right words.
  - **Covered by:** R1, R2, R3, R5, R6, R7, R8, R50, R53
- F2. Review a paragraph
  - **Trigger:** The owner asks Claude Code for the next paragraph.
  - **Actors:** A1, A2, A3, A5
  - **Steps:** The agent marks the figures and proposes facts. Code and the checking model check them. The owner reads the paragraph with its marks, facts and disagreements, and says what to change. The agent applies the changes, and code and the checking model check every changed or added fact again. The app shows the final list with any remaining disagreements, and the owner confirms.
  - **Outcome:** Every fact is approved, rejected or left open, so the paragraph is finished, and its decisions are saved in its file.
  - **Covered by:** R13, R26, R27, R28, R29, R30, R31, R35, R51, R52
- F3. Find and fill a gap
  - **Trigger:** The owner asks a question in working mode and sees unapproved facts or passages without facts.
  - **Actors:** A1, A2, A5
  - **Steps:** The owner sends the paragraph to the front of the queue, or continues in Claude Code. F2 runs for that paragraph. The owner asks again.
  - **Outcome:** The answer now includes the approved facts.
  - **Covered by:** R36, R37, R38, R39
- F4. Report a mistake
  - **Trigger:** The owner sees something wrong in an answer, flags its reference, and says whether the fact or the wording is wrong.
  - **Actors:** A1, A2, A5
  - **Steps, fact is wrong or the owner is unsure:** The fact disappears from results. In Claude Code the owner opens the flagged list, reads the paragraph and the note, and fixes, rejects or restores the fact. A fix is checked and confirmed as in F2. A restored fact returns to results only if the code checks pass; otherwise it stays hidden, and the owner can correct it, reject it, or fix the fact it clashes with and restore it again.
  - **Steps, wording is wrong:** The fact stays approved and visible. The question, the answer and the note are kept as a test case for answers.
  - **Outcome:** One correction changes every answer, tree and count that used the fact, and a wording mistake never hides a correct fact.
  - **Covered by:** R20, R32, R33, R52
- F5. Add a kind of fact
  - **Trigger:** The owner sees a category worth annotating that has no kind yet.
  - **Actors:** A1, A2, A5
  - **Steps:** The kind and its roles are defined. Finished paragraphs are extracted again for that kind only and reviewed.
  - **Outcome:** Counts for the new kind start as incomplete and fill up, and earlier approvals are unchanged.
  - **Covered by:** R15, R23, R34

### Acceptance Examples

Quotes and passage numbers below were checked in the six source files.
Each example assumes the paragraphs it names have been reviewed.

- AE1. **Covers R3, R9, R13, R16, R21.** Conflicting origins
  - **When** the owner asks how Aphrodite came to be,
  - **Then** the answer gives two versions. In one she arose from foam (*Theogony* 176: "a white foam spread around them from the immortal flesh, and in it there grew a maiden"; Ovid 4.581: "my birth was from the white foam of thy sea"). In the other she has parents (Apollodorus 1.3.1: Zeus, by Dione). The *Iliad* names both, with a separate reference for each: Zeus in 5.311 ("the daughter of Zeus, Aphrodite") and Dione in 5.363 ("her mother Dione"). Ovid appears in both versions, but supports only the father in this one: "But Jove, her father, cautioned her" (15.807), with a note that "her" is Aphrodite, named "Cytherea" in 15.779. Leaving out the mother is not a conflict with Apollodorus. The tree shows foam as an origin. More references that support either version are also correct.
- AE2. **Covers R10, R19, R22.** One passage citing older authors
  - **When** the owner asks how many children Niobe had,
  - **Then** Apollodorus 3.5.6 yields four attributed numbers: his own seven sons and seven daughters, Hesiod's ten and ten, Herodorus's two and three, and Homer's six and six. The *Iliad*'s own "six daughters and six lusty sons" is shown next to the number Apollodorus gives for Homer.
- AE3. **Covers R4.** Checking a popular belief
  - **When** the owner checks "Achilles was shot in the heel",
  - **Then** the answer says no passage was found in which Achilles is shot in the heel, and shows Apollodorus E.5.3, "shot with an arrow in the ankle by Alexander and Apollo". Passages that use "heel" for something else, such as *Iliad* 22.395 about Hector's feet, are not shown as support.
- AE4. **Covers R1, R2.** Follow-up
  - **Given** the previous question was about Niobe,
  - **When** the owner asks "and her father?",
  - **Then** the answer names Tantalus with its own reference to Apollodorus 3.5.6.
- AE5. **Covers R21, R22.** Two ages that do not conflict
  - **When** the owner asks how old Achilles was,
  - **Then** the answer gives nine, when Calchas made his declaration about Troy (Apollodorus 3.13.8), and fifteen, as admiral of the fleet (E.3.16), and does not call them a conflict.
- AE6. **Covers R25.** Missing is not zero
  - **When** the owner asks how many ships came from a place the Catalogue of Ships does not mention,
  - **Then** the answer says no number was found and does not say zero. For the Abantes it says forty, with the quote (*Iliad* 2.536).
- AE7. **Covers R23.** Incomplete count
  - **Given** Apollodorus is finished and the *Odyssey* is not,
  - **When** the owner asks how many nymphs there are,
  - **Then** each work has its own count and list, and the *Odyssey* is marked as not finished.
- AE8. **Covers R7, R37, R38.** Nothing approved yet
  - **Given** a question whose paragraphs are not reviewed,
  - **When** it is asked in the normal mode, **then** only quoted passages appear.
  - **When** it is asked in working mode, **then** unapproved facts appear as "not reviewed", and passages without facts are listed.
- AE9. **Covers R17, R18.** One event in three works
  - **When** the owner asks about the Calydonian boar hunt,
  - **Then** the accounts in Apollodorus 1.8.2–1.8.3, *Iliad* 9.529 onwards and Ovid 8.262 onwards appear side by side, and both of Apollodorus's versions of Meleager's death are shown.
- AE10. **Covers R6.** Invented reference
  - **When** the chat model cites a number the lookup did not return,
  - **Then** that answer is not shown.
- AE11. **Covers R20, R32.** Flagged fact
  - **Given** a flagged parentage fact,
  - **When** the owner opens a tree or count that used it,
  - **Then** the fact is absent from both until it is fixed or restored.
- AE12. **Covers R34.** Repeated extraction
  - **Given** a rejected fact,
  - **When** its paragraph is extracted again and the same fact is proposed,
  - **Then** it stays rejected.
- AE13. **Covers R29, R41, R51.** Agents cannot approve
  - **When** the working agent or the checking model tries to approve a fact without the owner's confirmation, through a tool, by editing a review file or by writing to the database,
  - **Then** nothing is approved, and the fact does not appear in the normal mode.
  - **When** the content of an approved fact is changed in its review file without a new confirmation,
  - **Then** the fact is proposed again after the next load.
- AE14. **Covers R50.** Reversed relationship with a valid reference
  - **Given** the approved fact that Dione is the mother of Aphrodite (Apollodorus 1.3.1),
  - **When** the chat model writes that Aphrodite is the mother of Dione and cites that fact,
  - **Then** that answer is not shown, although the reference exists and was returned by the lookup.
- AE15. **Covers R28, R52.** Corrected and restored facts are checked again
  - **When** the owner corrects a fact and the new quote is not in the paragraph,
  - **Then** the fact is not offered for confirmation.
  - **When** the checking model disagrees with a corrected fact that passes the code checks,
  - **Then** the owner sees the disagreement and can still approve the fact.
  - **When** the owner restores a flagged fact that now contradicts a fact approved in the meantime,
  - **Then** it stays flagged and hidden, and the owner sees the fact it contradicts.
- AE16. **Covers R33.** Wrong wording, correct fact
  - **Given** an approved fact that an answer words badly,
  - **When** the owner flags the wording,
  - **Then** the fact stays in answers, trees and counts, and the question is kept as a test case.
- AE17. **Covers R13, R23, R26, R31, R53.** An unclear "she"
  - **Given** *Theogony* 295 says "she bare another monster", Echidna, and the paragraph before it offers both Ceto and Callirrhoe as "she",
  - **When** the owner reviews the paragraph and leaves "she" open,
  - **Then** the paragraph can be finished, and its fact about Echidna's mother is not approved.
  - **When** the owner then asks who Echidna's parents were,
  - **Then** the answer gives Tartarus and Earth (Apollodorus 2.1.2). Separately it quotes *Theogony* 295 and labels Ceto and Callirrhoe as unresolved candidates. Neither appears in the tree or in a count.
  - **When** the owner asks the same before reviewing *Theogony* 295,
  - **Then** the normal mode names no candidates.
- AE18. **Covers R13, R18, R31, R51, R52.** A changed mark reaches another paragraph
  - **Given** three approved facts from *Theogony* 306, that "the maid with glancing eyes" is the mother of Orthus, Cerberus and the Hydra, where these words point to the name Echidna in 295,
  - **When** the owner changes which figure the name in 295 refers to,
  - **Then** before anything changes, the app lists the three facts from 306, runs the code checks and the checking model on them with the new figure, and shows every disagreement.
  - **When** the owner confirms the change without approving those facts again,
  - **Then** they return to proposed, and paragraph 306 is no longer finished.
- AE19. **Covers R10, R19, R54.** Source types in a comparison
  - **When** an answer compares the versions of Aphrodite's origin,
  - **Then** *Theogony* is labelled cosmology, Apollodorus handbook, and the *Iliad* and Ovid narrative poetry, and no version is called more reliable because of its type.
  - **When** an answer gives Hesiod's number of Niobe's children from Apollodorus 3.5.6,
  - **Then** it is labelled as a handbook citing Hesiod, not as cosmology.

### Success Criteria

- Every reference shown in the normal mode opens at words identical to its quote.
- When a fact turns out to be wrong, one correction fixes every answer, tree and count, with no second place to edit.
- The chat is useful before all six works are finished, because unreviewed paragraphs are still found as quotes.
- The number of approved facts grows with every review session.

### Scope Boundaries

**Deferred for later**

- Maps. Places are recorded from the start so this stays possible.
- More works, such as Hyginus, only after the original six are fully annotated.
- Translators' footnotes, such as Frazer's notes on Apollodorus, as a source of their own with the type "translator's commentary". The text of the notes is not in `texts/` yet.
- Running online. Visitors would only read and ask, flagging and review would stay on the owner's Mac, and a monthly limit on the API key would cap the cost.

**Not planned**

- Judging which ancient version is true.
- Checking the translations against the Greek.
- User accounts.
- A review page in the web app.

### Dependencies and Assumptions

- The six cleaned texts in `texts/` are unchanged copies of the first version's `ingestion/corpus/`, which was never in git.
- The branches `main` and `v1` must both be pushed, or only the owner's Mac has them.
- The translations are in the public domain, as `docs/TECH_GUARDRAILS.md` on the branch `v1` required.
- Anthropic's terms ask developers to use an API key for apps they build, so the web chat cannot run on the subscription.
- Assumption: scripted Claude Code runs count against the subscription's limits. Secondary sources say so, and no Anthropic page read so far confirms it.
- Assumption: a chat question costs about $0.0015 with Haiku 5.5, based on 10,000 input and 1,000 output tokens. The pilot will replace this figure.

### Outstanding Questions

**Deferred to Planning: product choices the owner makes later**

- How story answers are presented: a checked summary, quotes only, or quotes first with a summary on request. To be decided on pilot examples.
- Whether past chats are saved.
- Which results count as good enough for the pilot and for the hidden test questions. To be set before either is run.

**Deferred to Planning: technical design, to be settled with the owner one topic at a time**

1. Platform: Java, Spring Boot and Spring AI versions, and whether Spring AI is needed at all.
2. How positions in a frozen text are addressed, and what happens if a text ever needs a correction. This includes how footnotes will attach to a passage later: *Theogony* and the *Homeric Hymns* still contain the note numbers, while the Apollodorus text has none, so Frazer's notes would need the passage number.
3. The fact model: roles for each of the ten kinds, events, older authors, source types, sources that comment on another work, and how a conflict is computed. Two test cases for origins: Aphrodite's foam and her parents are two versions, while Athena leaping from Zeus's head and being his daughter are one story (Apollodorus 1.3.6).
4. The format of the review files, permanent IDs, and how a decision reaches both file and database.
5. The MCP tools, and how the owner's confirmation is enforced: no agent or hook can answer it, and R51 holds for files and database. A plain checksum is not enough, because an agent could recompute it.
6. The extraction steps in Claude Code, and whether the checking model judges a proposed fact or extracts again from scratch.
7. The set of lookups, the answer steps, the chat model, and how R50 is enforced. One option is that the app writes relationship statements from the fact's roles, because checking free prose cannot catch every reversal.
8. Search: a local embedding model combined with keyword search.
9. The web page: chat, tree and graph drawing, and the reading view.
10. The pilot, the test questions, and the build order.

### Pitfalls of the First Version

`DEV`, `GAP` and `ADR` numbers refer to `docs/DEVIATIONS.md`, `docs/deviations/phase1.md`, `docs/DATA-GAPS.md` and `docs/adr/`, which stay on the branch `v1`, together with the code and data files named below.

**Wrong data**

| Pitfall | Evidence | Rule now |
|---|---|---|
| Extraction never asked for a quote, so errors could not be checked | `ingestion/extraction/claim_extractor.py`; a fact could even cite the wrong passage (GAP-008) | R2, R28 |
| Parent and child were swapped | 288 of 639 rejections are typed `reversed_direction` | R14, R27 |
| A name check does not catch swapped roles | Only 28 of 560 rejected parentage claims (5%) lacked one of the names in their passage | R27, R29 |
| People were merged by similar spelling | 35 of 50 sampled merges were wrong (GAP-009, DEV-143) | R26 |
| Minor names in catalogues were attached to famous namesakes | At least 60 of 78 rejections in one batch (DEV-138) | R18, R26 |
| Identity was decided silently, with nothing to review | DEV-139 | R13, R18 |
| Labels were free text | 180 relation labels and 116 entity types | R14 |
| Set phrases were read as facts | Homer's praise formula made Zeus the father of Ajax (GAP-007) | R27, R29 |
| Some facts had no place in the model | Chaos has no parent, so its place in the lineage could not be stored (GAP-001) | R16 |
| "Conflict" had no definition | 576 approved groups, of which 106 had two or more sources | R21 |

**Corrections that did not hold**

| Pitfall | Evidence | Rule now |
|---|---|---|
| One fact was stored in two tables, and one was not reviewed | 162 rejected claims kept a matching row in the other table (GAP-012) | R20 |
| Fixes stopped at one of several files | 39 wrong rows stayed live (GAP-011) | R35 |
| Facts were loaded through Flyway scripts, which must not change after they run | A separate reseed script was needed, then needed its own fix (DEV-065, DEV-076) | R35 |
| Extraction overwrote or lost review decisions | DEV-101, DEV-140, DEV-142 | R34 |
| Rejections had no reason, so the correct fact on screen was lost | DEV-150 | R30 |
| Everything was extracted before the scope was set | 7,068 of 9,102 claims unreviewed | R31 |

**Fragile answers**

| Pitfall | Evidence | Rule now |
|---|---|---|
| The model wrote SQL | Wrong directions, endless recursion and missing sources (DEV-047, DEV-054, DEV-057, DEV-069) | R5 |
| Source details never reached the model, so it invented citations | DEV-049 | R6 |
| Tests with fake models hid real failures | DEV-049, DEV-050, DEV-054 | R46 |
| A count over missing data returned zero | DEV-026 | R25 |
| Citations were ranges that were too wide or shared | DEV-033, DEV-034 | R3, R11 |
| Test questions were adjusted to the answers | Expected words and routes were changed to match live output (DEV-048, DEV-062, DEV-063); question 15 in `evaluation/gold-questions.json` still requires "heel" for Achilles' death, which none of the six texts says | R46 |

**Process and technology**

| Pitfall | Evidence | Rule now |
|---|---|---|
| Checks replaced review | Over two days of building checks, 4 claims were approved (DEV-128) | Success Criteria |
| An automatic warning flagged nearly everything | A namesake rule marked 58 of 60 rows in one passage, with 19% precision (DEV-146) | Try a check on reviewed paragraphs before relying on it |
| Documents repeated numbers that went stale, and grew too long to read | DEV-115, DEV-129, DEV-131 | One requirements document and one design document, with no live counts |
| Formats and libraries were assumed instead of tried | Five of six texts did not match the planned patterns (DEV-029); the vector store library required its own table layout (DEV-025) | Try each library and format on real data before designing around it |
| Beta and mismatched versions broke the build | DEV-004, DEV-008, DEV-009 | Use released versions that support each other |
| Long jobs lost their work on failure and paid again | DEV-024, DEV-038 | Save after every paragraph and never redo finished ones |

**Worth keeping:** the six cleaned texts with their passage numbers, the paragraph boundaries, the read-only database user, running each answer test three times, and the 2,034 reviewed claims as a test set. Some of those reviews were done by agents, so samples need checking first.

### Sources and Research

- Original product idea: `docs/CONCEPT.md` on the branch `v1`.
- Text size: 3,326 passages in six works. The first group is 386 in Apollodorus, 85 in *Theogony* and 30 in the Greek part of the Catalogue of Ships (*Iliad* 2.484–2.759).
- Why review goes by paragraph and not by figure: the 20 most mentioned figures appear in 2,367 of the 3,326 passages, so going figure by figure would reopen the same passages repeatedly.
- Claude prices: [pricing page](https://platform.claude.com/docs/en/about-claude/pricing). Haiku 5.5 costs $0.10 per million input tokens and $0.50 per million output tokens for prompts up to 100,000 tokens.
- Subscription rules: [Claude Code legal and compliance](https://code.claude.com/docs/en/legal-and-compliance).
- Confirmation dialogs from an MCP server: [Claude Code MCP documentation](https://code.claude.com/docs/en/mcp). A hook can answer such a dialog, which design topic 5 must prevent.
- Permission prompts: [Claude Code permission modes](https://code.claude.com/docs/en/permission-modes). Tools matched by an explicit ask rule are not auto-approved in any mode.
- Spring AI: [2.1.0 release](https://spring.io/blog/2026/11/20/spring-ai-2-1-0-GA-available-now/).
- Local model candidates for a Mac with 48 GB: [Qwen 3.6 27B](https://openclawdc.com/blog/best-local-llms-48gb-ram/) and [Gemma 4 26B](https://threatfrontier.com/articles/best-open-weight-ai-models-48gb-apple-silicon-mac-2026). No comparison for this kind of extraction was found, so the pilot has to provide one.
