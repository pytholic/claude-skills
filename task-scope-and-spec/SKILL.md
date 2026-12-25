---
name: task-scope-and-spec
description: Scopes a loose engineering task into a tight, testable spec list. Use when the user gives background for a piece of work and wants the requirements narrowed down before implementation, for example "scope this", "what are the specs", "what's left for this task", "port this to", or "spec this ticket". Covers what must be true when the work is done; for task order, use planning-and-task-decomposition.
---

# Task scope and spec

Turn loose context (a description, ticket, link, branch, diff, or existing code) into a small, accurate spec list. The output is a decision aid, not a design doc.

**Narrow, don't expand.** Investigate broadly, report tightly. Leave out any detail that does not change what must be built or the acceptance criteria. The failure mode is a long, low-signal architecture summary.

## Investigate only as needed

- **Self-contained** (the ticket already states the requirements): write the specs from the given text. Don't open files speculatively.
- **Code-grounded** (a branch, diff, PR, "what's left", porting, or any claim about the current code): read the affected modules, contracts, callers, tests and similar implementations. Here the investigation is the value.

If a source can't be reached, note it and go on, unless it would materially change the specs.

## What the specs describe

- **New work:** what must be built.
- **In-progress work:** what is left.
- **Porting work:** the delta. Compare source behavior → target's current state → what is missing → what must adapt because the target differs.
- **Unclear or stale work:** what can be inferred, plus the mismatch.

Separate what you observed from what you infer. Never present an inference as fact, or invent a requirement the context doesn't support.

## Output

Return only this, one screen or less:

```markdown
**Goal:** <one sentence>

**Scope:** <local (one module) | cross-cutting (several modules, contracts or tests) | structural (shared interfaces, data flow, persistence)> — <what it touches>

**Specs:**
- <concrete, testable requirement: what must be true when done>
- ...

**Note:** <only if stated intent and observed context diverge>

**Needs a decision:** <only if a real blocker remains, as a question>
```

- Aim for 3–8 specs. Past about 10, or when specs span unrelated goals, split the task by user-visible outcome and say so.
- Specs state observable behavior. No implementation steps unless the step is the requirement. No nice-to-haves.
- Ask at most one clarifying question, and only if the answer would materially change the specs. If the goal itself is unclear, or the user says "interview me", interview first: one question at a time, each with your best guess. A useful partial spec beats a question.
