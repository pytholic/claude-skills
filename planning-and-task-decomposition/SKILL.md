---
name: planning-and-task-decomposition
description: Turns clear requirements into an ordered, verifiable implementation plan. Use when a spec or well-understood goal needs decomposition before coding, for example "plan this", "break this down", "create a task list", or "what order should we build this in". Covers how to build and in what order; when the requirements themselves are loose, use task-scope-and-spec first.
---

# Planning and task decomposition

Break a known goal into small, ordered tasks that can each be implemented, tested and reviewed in one focused session. Planning is read-only: write no code while this skill runs. The deliverable is the plan document.

## Check the input first

- **Requirements are concrete and testable:** plan directly.
- **Requirements are vague, or depend on unverified claims about the code:** run `task-scope-and-spec` and plan from its output.
- **Key context is missing:** interview the user, one question at a time, each with your best guess. Read any link they give before the next question.

Never plan on guessed requirements. An inference that stays in the plan goes under Open Questions as an assumption. Outside the interview, ask at most one question, and only if the answer would change task boundaries or order.

## How to slice

- **Vertical slices.** Each task is one complete, testable path that leaves the system working. Build a whole layer first only when a shared contract must exist. Then make that contract its own small task.
- **Risk first.** Within the dependency order, put high-risk and unknown-heavy tasks early.
- **Checkpoints.** Add one after every 2–3 tasks and at each phase boundary.
- **Size.** XS = one function or config, S = 1–2 files, M = 3–5 files. Split anything larger. A task whose title needs "and", or that needs more than 3 acceptance criteria, is two tasks.
- Fold setup, config and docs into the task that needs them.
- Every spec requirement maps to a task. List any that don't. Add nothing the spec doesn't require.

## Task format

```
## Task N: <short title>

**Description:** what this task accomplishes, and why now
**Acceptance criteria:** (≤3, each testable)
- [ ] ...
**Verification:**
- [ ] <test command and expected result>
- [ ] <what to observe when it runs for real, if applicable>
**Interfaces:** consumes / produces <exact names and signatures shared with other tasks; omit if none>
**Dependencies:** task numbers, or "None"
**Files:** exact paths (create / modify / test)
**Size:** XS | S | M
**Owner:** me | agent | pair   (who drives this task; default: me)
```

## Plan document

Save to `.claude/plans/YYYY-MM-DD-<task-name>.html` in the project. Follow `~/.claude/skills/shared/plan-template/rules.md` for the template, the checkboxes, and where progress is tracked. Make each phase a `<section>`.

```
# Implementation Plan: <name>

**Goal:** <one sentence>
**Approach:** <2–3 sentences: key architecture decisions, 1–2 lines of rationale each>

## Phase 1: <name>
Task 1 … Task N
### Checkpoint: <what must be green before continuing>

## Phase 2: …

## Parallelizable      <independent slices, contracts to define first; omit if none>
## Risks               <risk → impact → mitigation; omit if none>
## Open Questions / Assumptions
```

Then give a short summary in chat: goal, phase names, task count, checkpoints. Don't paste the full plan again.

## Handoff: the user drives

By default the user implements the plan and pairs with the agent. After approval, don't start implementing. Offer help per task:

- **Guide me:** the user writes the code. Use `guided-implementation`. Default for tasks marked `Owner: me`.
- **Implement it:** the agent does a task, or the whole plan if small. Take the acceptance criteria as the goal. End with a table: requirement, status, evidence (file, test or observed output). Then run `python-code-review` once if the change is large or risky.
- **Review my code:** use `python-code-review`.
- **Write tests:** use `write-tests`.

If work continues in a new session, write a handover first (`task-handover`).
