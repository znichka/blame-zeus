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

### Areas of Work

The work is divided into seven areas, each settled in its own sessions.

**Before both sides**

- [Area 1. Shared base](2026-12-26-1943-feat-area-1-shared-base-plan.md): platform, text positions, fact model, review file format.

**Annotating the sources**

- [Area 2. Planning and monitoring](2026-12-26-1943-feat-area-2-planning-and-monitoring-plan.md): what is reviewed first, progress, a backlog for findings, found errors and flags.
- [Area 3. Review from a Claude session](2026-12-26-1943-feat-area-3-claude-session-review-plan.md): extraction, checks, approval, and the MCP and command-line tools that areas 4 and 5 reuse.
- [Area 4. Review UI](2026-12-26-1943-feat-area-4-review-ui-plan.md): a page for reading a paragraph with its marks and facts and deciding on them.
- [Area 5. Review mode in the chat UI](2026-12-26-1943-feat-area-5-review-mode-in-chat-plan.md): a hidden or temporary debug mode in which annotations can be fixed.

**Building the solution**

- [Area 6. Tech design](2026-12-26-1943-feat-area-6-tech-design-plan.md): lookups, answer steps, search, chat model, answer tests.
- [Area 7. UI](2026-12-26-1943-feat-area-7-ui-plan.md): chat page, references, reading view, trees, graphs, tables, comparisons.

**Boundaries**

- Areas 6 and 7 read approved facts only through the format from area 1. They never change a review decision.
- Areas 3, 4 and 5 use the same tools and the same approval rules. No screen gets its own way to approve.
- Area 2 defines what a finding is and its states. Areas 3, 4, 5 and 7 only create or show findings.
- R40, R42, R44 and R45 cover areas 3 and 6, so they stay in this file.

**Order**

1. Area 1.
2. Area 2, which can also run alongside area 1.
3. Areas 3 and 6, in parallel.
4. Area 4 after area 3, and area 7 after area 6.
5. Area 5 last, after a proof of concept of areas 6 and 7.

**Files**

- A session works on one area. It reads this overview, its own file, the area 1 file, and the requirements in its "Needs" list.
- A session changes only its own area's file. A change to this overview, or to area 1 from another area, needs the owner's agreement.
- Every requirement, flow, example and pitfall is in one file and keeps its number. Other files refer to it by number and never repeat its text.
- To find a number, search `docs/plans/` for its definition, such as `- R31.`. A new one takes the next number that is free in all files.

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

Decisions that concern one area are in its file.

- **The work is divided into seven areas, each settled in its own sessions.** (session-settled: user-directed — chosen over settling all design topics from one document: each area can be worked on separately)
- **The shared base is an area of its own and comes first.** (session-settled: user-approved — chosen over making it part of the tech design: annotating and the chat both depend on it)
- **One overview and one file per area, nothing repeated.** (session-settled: user-approved — chosen over one requirements document and one design document: easier navigation and a smaller context for each session)
- **Annotate first, build the fact catalogue on top, and work from important to obscure.** Identity is settled in the text before facts depend on it. (session-settled: user-directed — chosen over a catalogue without annotation, a fully annotated edition, and extraction on demand: marks can be added gradually) Governs R12, R13, R14, R31.
- **A chat is the main screen.** (session-settled: user-directed — chosen over an explore-first browser: the owner wants to ask and get an answer, a visual and references) Governs R1, R8.
- **The normal mode shows only approved facts.** (session-settled: user-directed — chosen over marking unreviewed facts in the normal view: everything shown should be correct and linked to its source) Governs R7, R29, R53.
- **The owner reviews everything, in stages.** (session-settled: user-directed — chosen over reviewing risky facts plus samples: samples would let wrong facts through) Governs R29, R31.
- **Review happens in Claude Code and in a review UI.** (session-settled: user-directed — chosen over Claude Code only: the owner wants both, on the same tools) Governs R30.
- **Extraction, checking and review use the Claude subscription.** (session-settled: user-directed — chosen over paid API calls for this work: lower cost) Governs R44.
- **MCP access is part of the first version.** (session-settled: user-directed — chosen over adding it later: it makes testing easier) Governs R40.
- **No login.** (session-settled: user-approved — chosen over accounts: they would only be needed for stored chats, which are undecided)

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
  C --> R[Owner review in Claude Code or the review UI]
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

Only requirements that cover several areas, and two that are done (R47, R48). All others are in the area files.

**Access and operation**

- R40. MCP tools let Claude Code look things up, ask the full chat a question, and extract and review.
- R42. A command-line tool loads the texts, builds the search index, backs up and restores, and runs the answer tests.
- R44. Extraction, checking and review run on the owner's subscriptions, and the web chat uses an API key or a local model.

**Pilot and tests**

- R45. A pilot of about 40 paragraphs compares models for extraction, checking and chat before other parts are built on them, and measures how much of the subscription limit a paragraph uses.

**Starting over**

- R47. The repository keeps its name, the first version stays on the branch `v1`, and one new commit removes it from the main branch.
- R48. The six cleaned texts are stored in the repository, in `texts/`.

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

### Acceptance Examples

The examples are in the area files.
Quotes and passage numbers in them were checked in the six source files.
Each example assumes the paragraphs it names have been reviewed.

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

### Dependencies and Assumptions

- The six cleaned texts in `texts/` are unchanged copies of the first version's `ingestion/corpus/`, which was never in git.
- The branches `main` and `v1` must both be pushed, or only the owner's Mac has them.
- The translations are in the public domain, as `docs/TECH_GUARDRAILS.md` on the branch `v1` required.
- Anthropic's terms ask developers to use an API key for apps they build, so the web chat cannot run on the subscription.
- Assumption: scripted Claude Code runs count against the subscription's limits. Secondary sources say so, and no Anthropic page read so far confirms it.

### Outstanding Questions

Questions that concern one area are in its file, with the design topics 1–9.

**Deferred to Planning**

- Which results count as good enough for the pilot and for the hidden test questions. To be set before either is run.
- Topic 10. The pilot, the test questions, and the build order. The extraction and checking part of the pilot belongs to area 3, its chat part and the test questions to area 6, and each area sets its own build order.

### Pitfalls of the First Version

Pitfalls that concern one area are in its file.
`DEV`, `GAP` and `ADR` numbers refer to `docs/DEVIATIONS.md`, `docs/deviations/phase1.md`, `docs/DATA-GAPS.md` and `docs/adr/`, which stay on the branch `v1`, together with the code and data files named in the pitfalls.

**Process and technology**

| Pitfall | Evidence | Rule now |
|---|---|---|
| Checks replaced review | Over two days of building checks, 4 claims were approved (DEV-128) | Success Criteria |
| Documents repeated numbers that went stale, and grew too long to read | DEV-115, DEV-129, DEV-131 | One overview and one file per area, nothing repeated, with no live counts |
| Formats and libraries were assumed instead of tried | Five of six texts did not match the planned patterns (DEV-029); the vector store library required its own table layout (DEV-025) | Try each library and format on real data before designing around it |
| Beta and mismatched versions broke the build | DEV-004, DEV-008, DEV-009 | Use released versions that support each other |

**Worth keeping:** the six cleaned texts with their passage numbers, the paragraph boundaries, the read-only database user, running each answer test three times, and the 2,034 reviewed claims as a test set. Some of those reviews were done by agents, so samples need checking first.

### Sources and Research

- Original product idea: `docs/CONCEPT.md` on the branch `v1`.
- Subscription rules: [Claude Code legal and compliance](https://code.claude.com/docs/en/legal-and-compliance).
- Local model candidates for a Mac with 48 GB: [Qwen 3.6 27B](https://openclawdc.com/blog/best-local-llms-48gb-ram/) and [Gemma 4 26B](https://threatfrontier.com/articles/best-open-weight-ai-models-48gb-apple-silicon-mac-2026). No comparison for this kind of extraction was found, so the pilot has to provide one.
