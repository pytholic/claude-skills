---
name: hac-init
description: Set up, use, and migrate the .hac/ (Human-Agent Context) directory in any project. Use when the user says "set up hac", "add .hac", "set up working memory", "initialize hac", "create a hac task", "close the hac task", "wrap up hac", or "migrate hac". Also use before opening a PR for a tracked task, when beginning multi-session work in a project without .hac/, and when a project still uses the old layout (status.md, master index in README.md, one file for each finished task). Language-agnostic.
---

# HAC — Human-Agent Context

HAC is a shared context layer in the repo. A human or an agent reads it to learn
the state of the project in about 30 seconds. HAC is not a project management tool.

HAC answers three questions:

1. **What is open now?** → `tasks.md` and the open task files.
2. **Why is the code like this?** → `decisions.md`.
3. **What did we do before, and what did we learn?** → `log/`.

Git, the PR, and Jira keep the code changes. HAC keeps the state, the reasons, and
the lessons. Do not copy PR or review state into HAC.

---

## Terms

Use these terms. Use each term for one concept only.

| Term | Meaning |
|---|---|
| **key** | The ID of a task. Use the ticket ID (for example `MOPS-2570`). If there is no ticket, use a short slug (for example `docs-ia`). |
| **task line** | One line in `tasks.md` for one open task. |
| **task file** | `tasks/<key>-<slug>.md`. The full workspace of one open task. Optional. |
| **record** | A short summary of one finished task, in a log file. |
| **log file** | `log/YYYY-MM.md`. All records of the tasks closed in that month. |
| **close** | Write the record, remove the task line, and delete the task file. |

---

## Layout

```
.hac/
├── README.md        # What HAC is and the rules. Changes only when the process changes.
├── tasks.md         # Open tasks only. One task line for each task.
├── decisions.md     # Why we chose X over Y. Append-only.
├── tasks/           # Task files of open tasks only.
│   └── .gitkeep
└── log/             # Records of finished tasks. One log file for each month.
    └── .gitkeep
```

Plus one line in the project `.gitattributes`:

```
.hac/log/*.md merge=union
```

**Size rule:** `tasks.md` and `tasks/` hold open work only. When a task closes, it
leaves both. Only `log/` grows, and it grows by one small file each month.

---

## Triage gate

- **Trivial work** (one-file edit, format fix, quick question): do not use HAC.
- **Non-trivial work** (several steps, several sessions, design change): use HAC.
- Do not create `.hac/` without telling the user. If you are not sure, ask.

---

## Workflows

### A. Start a session

1. Read `tasks.md`.
2. Read the task file of the task you work on, if it exists.
3. Read the top of `decisions.md` if the work touches a design choice.

Do not read `log/` at session start. Search it only when you need history:

```bash
grep -n -A15 '^## MOPS-2570 ' .hac/log/*.md
```

### B. Open a task

Do this **before** the work starts. Never open a task for work that is already done.

1. Add a task line to `tasks.md` (format below).
2. If the task has several steps or several sessions, create a task file from the
   template. Link it from the task line.
3. Small tasks get a task line only. That is correct, not a gap.

### C. During the work

- Update the task file: tick plan steps, add findings and dead ends.
- At the end of a work block, add one entry to the session log of the task file.
- Change the status in the task line when it changes (🟢 → 🔴 → 🟢).
- Add `next:` or `blocked:` under the task line when it helps the next reader.
- For an idea that is out of scope, add a 🔵 task line. Do not create a task file.

### D. Record a decision

Append the decision to `decisions.md` (Context / Choice / Why / Rejected) and add
one row to its quick-reference table. Never edit or remove a past decision. To
change a decision, add a new one that supersedes it.

### E. Close a task — before the PR opens

This is the most important workflow. Do it in the last commit of the branch,
**before** `gh pr create`. If you do not close the task before the PR, the task
stays open on `main` after the merge.

1. Write the record (format below). Take the facts from the task file and the
   session. Keep only what a future reader needs.
2. Append the record to `log/YYYY-MM.md`. Use the month of today (the close date),
   not the merge date. If the log file does not exist, create it. Do not add a
   header to a log file.
3. If the task produced a design choice, add it to `decisions.md` (workflow D) and
   name it in the record.
4. Remove the task line from `tasks.md`. Remove its `next:` or `blocked:` line too.
5. Delete the task file, if it exists.
6. Commit these changes on the branch.

The squash merge then adds the record to `main` and removes the task file.

**One task, several PRs:** usually each PR has its own ticket, so each PR closes its
own task. If several PRs use the same key, add `[multi-PR]` to the task line. The
CI check then lets the task stay open. Remove the tag and close the task in the
last PR.

**A task that is cancelled:** close it the same way. Write "Cancelled" and the
reason in the Outcome field.

### F. Set up HAC in a new project

1. Get the project name and a one-line description from `CLAUDE.md`, `README.md`,
   `pyproject.toml`, or `package.json`. Ask the user only if they are missing.
2. Create the layout above from the templates below. Replace `PROJECT_NAME` and
   `PROJECT_DESCRIPTION`.
3. Add the `.gitattributes` line.
4. Make sure `.hac/` is not in `.gitignore`.
5. Install the CI check (section "CI check").
6. Add the HAC section to the project `CLAUDE.md` (section "Project CLAUDE.md").
   First search the project and global `CLAUDE.md` for an HAC section. Do not add a
   second copy.
7. Tell the user what you created.

### G. Migrate a project from the old layout

The old layout has `status.md`, a master index in `README.md`, and a task file for
every task, finished or not. Do the migration on a new branch, in one PR.

1. **Make an inventory.** List every task file, every row in `status.md`, every
   parked idea, and every row in the `README.md` master index.
2. **Find tasks that are finished but still marked open.** For each open row, search
   `main` for a merged commit with the key:
   ```bash
   git log -1 --format='%h %ad %s' --date=short --grep='MOPS-2570' origin/main
   ```
   A match in another ticket's commit message is not proof. Show the user a table
   (key, status, matched commit) and ask which tasks to close. Do not close them
   without an answer.
3. **Distill finished tasks.** For each finished task, write a record into the log
   file of the month in which it finished (the done date in the old index, else
   the date of the merged commit). A finished task with no task file gets a short
   record from its index row: heading, metadata line, Goal, Outcome.
4. **Move open tasks.** Each open row becomes a task line in `tasks.md`. Keep its
   task file in `tasks/`, but remove the status table from the file (the status
   lives in the task line now). Each parked idea becomes a 🔵 task line.
5. **Clean up.** Delete the task files of finished tasks. Delete `status.md`.
   Replace `.hac/README.md` with the new template. Remove the decisions table from
   `README.md` (the quick-reference table in `decisions.md` stays).
6. **Install.** Add the `.gitattributes` line, the CI check, and the new
   project `CLAUDE.md` section.
7. **Fix references.** Search the repo for `status.md`, `.hac/README.md`, and
   "master index" (docs, `CLAUDE.md`, CI path filters, lint config). Update each one.
8. **Report.** Give the user counts (records written, tasks still open, files
   deleted) and the list of tasks you closed with their evidence.

Records from a migration keep their original done date. All records go in one PR,
so the large diff is a one-time cost.

---

## Formats

### Task line (in `tasks.md`)

```markdown
- 🟢 MOPS-2416 · NGIQ DAG implementation · @pytholic · P1 · since 2026-09-03 · [file](tasks/mops-2416-ngiq-dag.md)
  - next: wire positioning outcomes into Breast:1.0
- 🔴 MOPS-2458 · Multi-image NGIQ fixtures · @jay.lee · P2 · since 2026-09-11
  - blocked: waiting for research fixtures
- 🔵 ngiq-mask-outcomes · NGIQ mask outcomes on the Breast:1.0 wire · from MOPS-2491 · since 2026-09-22
```

- Fields are separated by ` · `. The order is: status, key, title, owner, priority,
  start date, link. A parked idea has no owner and no priority; give its origin.
- Do not use a table. Tables get re-padded, and then every PR conflicts.
- Order: P0, then P1, then P2. In each priority: 🟢, then 🔴, then 🔵 (parked ideas last).

### Record (in `log/YYYY-MM.md`)

```markdown
## MOPS-2570 · Empty medical_images skips the CLI
@tony.superb · P1 · 2026-10-20 → 2026-10-21

- **Goal:** Smoke case t-cmmn-007 (`medical_images: {}`) failed in Breast conversion.
- **Outcome:** `run_research_cs_ngiq_cli` returns `[]` and does not call the CLI.
  The case emits Breast:1.0 with `view_outputs: {}`.
- **Findings:** The ValueError stays for a case that has images but emits nothing.
  That is a real failure, not an empty case.
- **Dead ends:** —
- **Decisions:** —
- **Follow-ups:** —
```

- The heading must start with `## <key> · `. The CI check and `grep` use it.
- **Goal** and **Outcome** are mandatory. Write `—` for an empty field.
- Keep each record to about 10–20 lines. Keep facts, results, numbers, and file or
  symbol names. Do not copy checklists or session logs.
- Put a blank line between records.

---

## Templates

### .hac/README.md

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

## Find history

```bash
grep -n -A15 '^## MOPS-2570 ' .hac/log/*.md
```
````

### .hac/tasks.md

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

### .hac/decisions.md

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

### .hac/tasks/<key>-<slug>.md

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

---

## CI check

`scripts/check_hac.py` in this skill checks that a PR closes its task. It uses only
the Python standard library.

For a PR, the script gets the key from the branch name (for example `MOPS-2570` in
`MOPS-2570` or `feat/MOPS-2570-empty-images`). Then:

- **Pass** if the task line has `[multi-PR]`. The task can stay open.
- **Fail** if the key still has a task line in `tasks.md`.
- **Fail** if a task file for the key still exists in `tasks/`.
- **Fail** if the task was open on the base branch and no record with the key
  exists in `log/`.
- **Pass** in all other cases, for example a branch with no key, or a small fix that
  HAC never tracked.

To install it in a project:

1. Copy `scripts/check_hac.py` to the project (for example `scripts/ci/check_hac.py`).
2. Add a CI job that runs it on pull requests. GitHub Actions example:

   ```yaml
   hac-check:
     if: github.event_name == 'pull_request'
     runs-on: ubuntu-latest
     steps:
       - uses: actions/checkout@v4
         with:
           fetch-depth: 0
       - uses: actions/setup-python@v5
         with:
           python-version: "3.12"
       - run: >
           python scripts/ci/check_hac.py
           --branch "${{ github.head_ref }}"
           --base "origin/${{ github.base_ref }}"
   ```

3. If the project has a CI job that already lints `.hac/`, add the step there.
   If CI runs only on some paths, make sure the HAC check runs on every PR.

Run it locally before `gh pr create`:

```bash
python scripts/ci/check_hac.py --base origin/main
```

---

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
```

Change the script path if the project keeps it elsewhere.

---

## Rules

- Do not use HAC for trivial one-off work.
- Open a task before the work. Never open a task for work that is already done.
- Close the task before the PR opens. Never leave a task open after its last PR.
- `tasks.md` and `tasks/` contain open work only.
- One task line for each task. No tables in `tasks.md`.
- A record is a summary, not a copy of the task file.
- `log/` is append-only. Do not edit past records, except to fix a fact that is wrong.
- `decisions.md` is append-only.
- Do not copy PR or review state into HAC. If a task waits for a review, mark it 🔴.
- Keep `.hac/` tracked in git.
- Do not add files or folders to `.hac/` unless the user asks.
