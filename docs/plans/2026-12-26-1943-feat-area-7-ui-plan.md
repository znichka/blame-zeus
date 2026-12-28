---
title: Area 7 UI - Plan
type: feat
date: 2026-12-26
topic: area-7-ui
artifact_contract: ce-unified-plan/v1
product_contract_source: ce-brainstorm
execution: code
---

# Area 7 UI - Plan

## Goal Capsule

- **Objective:** The owner can read an answer, check each statement in its source, and see a tree, graph, table or comparison when one fits.
- **Product authority:** The owner. This file covers area 7 only; the other areas are not active scope.
- **Open blockers:** The answer steps and the set of lookups in area 6 (topic 7).

---

## Product Contract

### Summary

The chat page, references, the reading view, trees, graphs, tables and comparisons.

<!-- ce-section: work-relationships -->
### Needs

Read the [overview](2026-12-26-1546-feat-sourced-myth-chat-plan.md) and [area 1](2026-12-26-1943-feat-area-1-shared-base-plan.md) in full, and these requirements in other files.
The session for this area can extend the list.

- R32, R33 in [area 2](2026-12-26-1943-feat-area-2-planning-and-monitoring-plan.md): flagging from a reference.
- R2, R4, R7, R50, R53 in [area 6](2026-12-26-1943-feat-area-6-tech-design-plan.md): what an answer contains.

### Requirements

**Asking and answering**

- R3. Hovering a reference shows the quote, work and passage, and clicking it opens the full text in a separate tab at the highlighted words. The quote is always word for word; when it uses a pronoun or a description, a separate note says who is meant and where that figure is named.

**Visuals**

- R8. The type of result decides the visual: ancestry gives a tree, relations give a graph, ship lists give a table, and other results give none.
- R9. A tree or graph draws every version at once, with one line style per source and a filter by source. A tree never draws a figure as its own ancestor. Claims that would close such a loop are drawn as separate branches.
- R10. Differing events and numbers are compared side by side with their quotes.

### Acceptance Examples

Examples in other files that also cover this area: AE1, AE2, AE19 in [area 1](2026-12-26-1943-feat-area-1-shared-base-plan.md).

### Outstanding Questions

**Deferred to Planning: technical design, to be settled with the owner one topic at a time**

- Topic 9. The web page: chat, tree and graph drawing, and the reading view.
