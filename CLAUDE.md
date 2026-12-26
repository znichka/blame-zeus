# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

**blame-zeus** is a chat about Greek mythology where every statement opens the exact words of the ancient text it came from, and differing versions are shown side by side.
This is the second version, written from scratch in Java. The first version is on the branch `v1`.

- `docs/plans/2026-12-26-1546-feat-sourced-myth-chat-plan.md`: requirements, pitfalls of the first version, and the technical design topics
- `docs/CONCEPT.md`: the original idea; where it differs from the requirements, the requirements win

## Git Workflow

**Never run `git commit` (or `git push`) in this repository — all commits are manual, made by the
user.** This holds even when asked to "commit" or "commit this" in the moment: stage or describe the
change and let the user run the commit themselves. Leaving changes uncommitted in the working tree is
the expected end state of a session here, not an oversight to fix.

The GitHub repository is public. Never stage secrets or personal data; API keys stay in `.env`, which is ignored.

## Current Stage

The technical design is being settled with the owner, one topic at a time.
Do not choose libraries, create modules or write code for a topic before it is settled.

## Settled Rules

- The files in `texts/` are frozen. Never edit them.
- Public-domain translations only. No HTML scraping.
- Only the owner approves facts. No agent, script or hook may approve one.
- Code, documents and tests from `v1` are reference only. Do not copy its data in as approved.
- Record decisions in the requirements and design documents, not in a separate log.
