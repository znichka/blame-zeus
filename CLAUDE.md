# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

**blame-zeus** is a chat about Greek mythology where every statement opens the exact words of the ancient text it came from, and differing versions are shown side by side.
This is the second version, written from scratch in Java. The first version is on the branch `v1`.

- `docs/plans/2026-12-26-1546-feat-sourced-myth-chat-plan.md`: overview with the goal, shared decisions, scope, and the seven areas of work with their boundaries and order
- `docs/plans/*-feat-area-<number>-*-plan.md`: one file per area, with its requirements, pitfalls, design topics and later its technical design

## Git Workflow

The GitHub repository is public. Never stage secrets or personal data; API keys stay in `.env`, which is ignored.

## Areas of Work

- Each session works on one area. If the owner has not named it, ask.
- Before starting, read the overview, the area's file, the area 1 file, and the requirements in the area's "Needs" list.
- Change only that area's file. A change to the overview, or to area 1 from another area, needs the owner's agreement.
- Write each requirement, flow, example and pitfall in one file only, and refer to it elsewhere by its number.

## Current Stage

The technical design is being settled with the owner, one topic at a time.
Do not choose libraries, create modules or write code for a topic before it is settled.

## Settled Rules

- The files in `texts/` are frozen. Never edit them. The only exception: before anything is annotated, the owner corrects errors once that are only in our files and not in their source (area 1, "Positions in the Texts").
- Public-domain translations only. No HTML scraping.
- Only the owner approves facts. No agent, script or hook may approve one.
- Code, documents and tests from `v1` are reference only. Do not copy its data in as approved.
- Record decisions in the overview and the area files, not in a separate log.
