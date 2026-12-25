---
name: hac-init
description: Set up, use, and migrate the .hac/ (Human-Agent Context) directory in any project. Use when the user says "set up hac", "add .hac", "set up working memory", "initialize hac", "create a hac task", "update hac", "close the hac task", "wrap up hac", or "migrate hac". Also use before opening a PR for a tracked task, when beginning multi-session work in a project without .hac/, and when a project still uses the old layout (status.md, master index in README.md, one file for each finished task). Language-agnostic.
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

## Writing style

Always use the ASD-STE100 (Simplified Technical English) guidelines for all output
of this skill: the text in `.hac/` files and your messages about HAC.

- Use short sentences: about 20 words for a step, 25 words for a description.
- Use the active voice. Put one idea in each sentence.
- Use one term for one concept (see "Terms").
- Keep identifiers, numbers, commands, quoted errors, and the fixed formats below
  unchanged.
- Apply this to new text. Do not rewrite past records or decisions.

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
2. If the task has several steps or several sessions, create a task file from
   [templates.md](templates.md). Link it from the task line.
3. Small tasks get a task line only. That is correct, not a gap.

### C. During the work

- Update the task file: tick plan steps, add findings and dead ends. The task file is
  the only record of progress. If the task also has an HTML plan in `.claude/plans/`,
  the plan holds the design; do not tick steps there.
- At the end of a work block, add one entry to the session log of the task file.
- Change the status in the task line when it changes (🟢 → 🔴 → 🟢).
- Add `next:` or `blocked:` under the task line when it helps the next reader.
- For an idea that is out of scope, add a 🔵 task line. Do not create a task file.

### D. Record a decision

Append the decision to `decisions.md` (Context / Choice / Why / Rejected) and add
one row to its quick-reference table. Never edit or remove a past decision. To
change a decision, add a new one that supersedes it.

### E. Close a task — before the PR opens

**"Update hac" can mean close.** If the user says "update hac" (or similar) and the
work is done or a PR is next, do this workflow, not only workflow C. If you are not
sure whether the work is done, ask in one line.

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
2. Create the layout above from [templates.md](templates.md). Replace `PROJECT_NAME` and
   `PROJECT_DESCRIPTION`.
3. Add the `.gitattributes` line.
4. Make sure `.hac/` is not in `.gitignore`.
5. Install the CI check ([ci-check.md](ci-check.md)).
6. Add the HAC section to the project `CLAUDE.md` (last section of
   [templates.md](templates.md)). First search the project and global `CLAUDE.md` for an
   HAC section. Do not add a second copy.
7. Tell the user what you created.

### G. Migrate a project from the old layout

The old layout has `status.md`, a master index in `README.md`, and a task file for
every task, finished or not. If the project has it, or the user says "migrate hac",
read `migrate.md` in this skill directory and follow it.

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
