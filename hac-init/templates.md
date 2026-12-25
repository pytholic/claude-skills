# HAC templates

Used by workflows B (task file), F and G (all files).

## .hac/README.md

````markdown
# .hac — Human-Agent Context

This directory is the shared context layer for humans and AI agents on this
project. Read it to learn the state of the project in about 30 seconds.

## Files

| File | Contents | When it changes |
|---|---|---|
| `tasks.md` | Open tasks. One line for each task. | When a task opens, changes status, or closes |
| `tasks/<key>-<slug>.md` | Workspace of one open task: plan, findings, session log | During the task. Deleted when the task closes |
| `log/YYYY-MM.md` | Records of the tasks that closed in that month | When a task closes |
| `decisions.md` | Why we chose X over Y | When a design decision is made |

## Rules

- `.hac/` is tracked in git. It is project knowledge.
- Open a task before the work starts. Never open a task for finished work.
- **Close the task before the PR opens.** Closing means: append a record to
  `log/YYYY-MM.md`, remove the task line, and delete the task file.
  The CI check fails the PR if the task is still open.
- `decisions.md` is append-only. Never edit or remove a past entry.
- Do not use HAC for trivial one-off fixes.
- Write all new text in `.hac/` with the ASD-STE100 guidelines.

## Find history

```bash
grep -n -A15 '^## MOPS-2570 ' .hac/log/*.md
```
````

## .hac/tasks.md

```markdown
# Tasks — PROJECT_NAME

> PROJECT_DESCRIPTION

Open tasks only. A task leaves this file when it closes; its record goes to `log/`.

<!-- One line for each task. Format: status · key · title · @owner · priority · since date · [file](tasks/…)
     Order: P0 → P1 → P2. In each priority: 🟢, then 🔴, then 🔵. Do not use a table. -->

## Open

_No open tasks._

---

**Status:** 🟢 Active — work in progress · 🔴 Blocked — waiting for something outside the task ·
🔵 Parked — an idea for later, not scheduled.
A finished task is not a status. It is closed and leaves this file.

**Priority:** P0 — must be done now, blocks other work · P1 — do next · P2 — do when time allows.
```

## .hac/decisions.md

```markdown
# Decisions — PROJECT_NAME

## Quick Reference

<!-- Newest first. One row for each decision. -->

| Date | Decision | Choice | Impact |
|------|----------|--------|--------|
| _No decisions yet_ | | | |

---

<!-- Append new decisions below this line, newest first.

## YYYY-MM-DD: Decision title
- **Context:** What situation or constraint caused this decision?
- **Choice:** What did we decide?
- **Why:** Why this option?
- **Rejected:** Which alternatives did we reject, and why?
-->
```

## .hac/tasks/<key>-<slug>.md

Create a task file only when the task needs one (workflow B).

```markdown
# MOPS-XXXX — Task title

**Owner:** @name · **Created:** YYYY-MM-DD · **Ticket:** [MOPS-XXXX](link)

## Goal

What must be true when this task is done, and why.

## Plan

- [ ] Step 1
- [ ] Step 2

## Findings

Facts found during the work. Numbers, file names, results.

## Dead ends

Things we tried that did not work, and why.

## Open questions

Unknowns that must be answered.

## Session log

- **YYYY-MM-DD:** What happened. What is next.
```

The sections match the record fields. This makes the close step easy.

## Project CLAUDE.md

Add this section to the project `CLAUDE.md` (workflows F and G):

```markdown
## HAC — Human-Agent Context

This repo uses `.hac/` as shared working memory. It is tracked in git.
Use the `hac-init` skill for all HAC work. Install it with
`/plugin install hac-init@pytholic-skills`.

- **Session start:** read `.hac/tasks.md`, then the task file of your task.
- **New non-trivial work:** before you start, add a task line to `.hac/tasks.md`.
  For multi-step work, also create a task file in `.hac/tasks/`.
- **Before you open a PR:** close the task. Append a record to
  `.hac/log/YYYY-MM.md`, remove the task line, and delete the task file.
  CI (`scripts/ci/check_hac.py`) fails the PR if the task is still open.
- **Design decisions:** append to `.hac/decisions.md`.
- **History:** `grep -n -A15 '^## <KEY> ' .hac/log/*.md`.
- **Writing style:** always use the ASD-STE100 guidelines for `.hac/` text and
  HAC messages.
```

Change the script path if the project keeps it elsewhere.
