# hac-init

Sets up and maintains the `.hac/` (Human-Agent Context) directory in a project.
HAC is a shared context layer in the repo. A human or an agent reads it to learn
the state of the project in about 30 seconds.

## Install

```
/plugin marketplace add pytholic/claude-skills
/plugin install hac-init@pytholic-skills
```

To update:

```
/plugin marketplace update pytholic-skills
/plugin install hac-init@pytholic-skills
```

## What HAC keeps

```
.hac/
├── README.md        # What HAC is and the rules
├── tasks.md         # Open tasks only. One line for each task.
├── decisions.md     # Why we chose X over Y. Append-only.
├── tasks/           # Workspace files of open tasks only
└── log/YYYY-MM.md   # Short records of finished tasks, one file for each month
```

- **Open work** is in `tasks.md` and `tasks/`. These stay small, because a task
  leaves them when it closes.
- **History** is in `log/`. Each finished task leaves a record of 10–20 lines:
  goal, outcome, findings, dead ends, decisions, follow-ups.
- **Reasons** are in `decisions.md`.

## The task life cycle

1. **Open** — before the work starts, add a task line to `tasks.md`. For multi-step
   work, also create a task file in `tasks/`.
2. **Work** — the agent updates the task file: plan, findings, session log.
3. **Close** — in the last commit, **before the PR opens**, the agent:
   - appends a record to `log/YYYY-MM.md` (the month of the close date),
   - removes the task line from `tasks.md`,
   - deletes the task file.
4. **Merge** — the squash merge adds the record to `main` and removes the task file.

A CI check (`scripts/check_hac.py`) fails the PR if the task is still open.
This stops open tasks from staying on `main` after the merge.

## What to say to Claude

| You want to | Say |
|---|---|
| Set up HAC in a project | "set up hac" |
| Move a project from the old HAC layout | "migrate hac" |
| Start tracking a task | "create a hac task for MOPS-1234" |
| Continue a task | "read hac and continue MOPS-1234" |
| Save progress during the work | "update hac" |
| Record a decision | "record this decision in hac" |
| Park an idea | "park this idea in hac" |
| Close a task before the PR | "update hac" before the PR, "close the hac task", or "wrap up hac" |
| Find old work | "what did we do in MOPS-1234?" |

## Find history yourself

```bash
grep -n -A15 '^## MOPS-1234 ' .hac/log/*.md
```

## How Claude learns the protocol

Claude must know the HAC protocol to read and update `.hac/` without a prompt.
There are two ways:

- **Per project (automatic):** `hac-init` adds a short HAC section to the project
  `CLAUDE.md`. That section tells Claude to use this skill.
- **Global (manual, one time):** copy the block below into `~/.claude/CLAUDE.md`.
  Then every project with `.hac/` works without a project section.

````markdown
## HAC — Human-Agent Context (.hac/ directory)

Projects may have a `.hac/` directory: a shared context layer in git. Use the
`hac-init` skill for all HAC work. It has the formats, templates, and workflows.
Skip HAC for trivial fixes, format changes, single-file edits, or work that ends
in one short session.

- **Session start:** read `.hac/tasks.md`, then the task file of your task.
  Search `.hac/log/` only when you need history.
- **New non-trivial work:** before you start, add a task line to `.hac/tasks.md`.
  For multi-step work, also create a task file in `.hac/tasks/`.
  Never open a task for work that is already done.
- **During work:** update the task file (plan, findings, dead ends, session log).
- **Decisions:** append to `.hac/decisions.md`. It is append-only.
- **Before the PR opens:** close the task. Append a record to
  `.hac/log/YYYY-MM.md`, remove the task line, and delete the task file.
- **Old layout** (`status.md`, master index in `README.md`): offer to migrate with
  `hac-init`.
- **Writing style:** always use the ASD-STE100 guidelines for `.hac/` text and
  HAC messages.
````

## Maintainer note

`migrate.md` is only for projects on the old layout (`status.md` and a master index
in `README.md`). When no project uses the old layout, delete `migrate.md`, workflow G
in `SKILL.md`, and the "migrate" words in the skill description.
