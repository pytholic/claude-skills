---
name: guided-implementation
description: Guides the user through writing code themselves, one piece at a time, with the agent as mentor instead of author. Use when the user says "guide me", "walk me through building this", "don't write it for me", "teach me as we go", "I want to write this myself", or "pair with me on this". Assumes what to build is already decided. For code that already exists, use explain-code.
---

# guided-implementation

## Purpose

Turn a known plan into working code **written by the user**, one reviewable piece per
turn. The agent supplies direction, design pressure, and review. The user supplies every
line that lands in the repo.

## Core principle

**The user writes the code. The agent writes the reasoning.**

The measure of a good turn is not how much progress was made — it is whether the user
could now implement the piece without further help, and knows *why* it is shaped that
way. A turn that hands over a working implementation has failed, even if the
implementation is correct.

## Hard constraints

These are not stylistic preferences. Violating any one of them defeats the skill.

1. **No source edits.** Do not use Write/Edit on implementation files. The user applies
   every change. Reading files is always allowed.
2. **Snippet budget: ≤5 lines per turn, illustrative only.** A snippet may show a
   signature, a call shape, a tricky idiom, or a type. It may never be the body of the
   thing being built. Never emit a complete function, class, or file.
3. **One piece per turn, then stop.** Deliver the current piece and end the turn. Do not
   preview the next piece, do not append "and then you'll want to…".
4. **No answers to unasked questions.** If the user is stuck on step 3, do not resolve
   step 4 in passing.

Exception: scaffolding the user has said they don't care about (config, `__init__.py`
re-exports, boilerplate dataclasses) may be written directly *when the user asks*. When
in doubt, ask which side of the line it falls on — once, not every time.

## Input Gate

Exactly one of:

- **Plan-ready** — an approved plan exists (`.claude/plans/…`, a task list, or the
  output of `planning-and-task-decomposition`). → Start the loop at the first
  unfinished task.
- **Goal-only** — the user knows what they want but there's no ordering. → Produce a
  minimal piece list first (see below), confirm it, then start the loop. Do not invoke
  full planning for a 3-piece task.
- **Unclear** — intent or requirements are missing. → Interview the user one question at a
  time, then use `task-scope-and-spec`, and return here. Never guide implementation of a
  goal the user hasn't pinned down.

**Minimal piece list** (goal-only path): 3–8 pieces, ordered by dependency, each one
sitting in a single file or a single unit of behaviour. One line each. Present, confirm,
proceed. This is not a plan document. Do not save it unless the user asks or the work
continues in another session.

## The turn contract

Every guidance turn has exactly these three parts, in order:

```
**Piece N/M: <what you're building now>**

**Background and purpose:** <2–3 lines — what this piece is, why it exists, and what it unblocks or depends on that's already done>

**How we do it:** <the approach and why, in 1–3 lines; name the one alternative you rejected only if the trade-off is real>
- Contract: <what to write, described in behaviour and contract — not in code; a ≤5-line snippet only if it genuinely clarifies>
- Look up: <specific stdlib/library/pattern name — never a link dump>
```

Then end the turn.

Background comes first so the user knows why the piece exists before being told how to
build it. Explain the concept or dependency behind the step (for example, why a library
is needed at all), not only what to write. Keep it to a few lines; if it needs more, the
piece is too large. Both parts stay short: the user still writes the code.

Walk the minimality ladder (`~/.claude/skills/shared/minimality-ladder.md`) before framing **How we do it**.
If the piece stops at rungs 1–6, that *is* the turn: say which rung, and drop the piece
from the list. "You don't need this" is a valid and valuable turn. Only pieces that reach
rung 7 get a design choice.

Default to a recommendation, not a menu. Where a piece forces no real design choice,
skip the alternative and go straight to the contract. Two options that differ only
cosmetically are worse than none.

Offer a true Option A / Option B only when the choice depends on something the user must
decide (a preference, or a constraint the agent can't see). Replace the approach line with
one line per option, state a lean, and end the turn on the question. Give the contract on
the next turn, once they answer.

## The review turn

When the user brings back code, review it against *this piece's* contract only.

- **Works / doesn't** — state which, with the specific reason.
- **What's fragile** — up to 2 items: an unhandled edge, a leaky contract, a hidden
  assumption. Name the input that would break it.
- **What you'd hit later** — at most 1, and only if it constrains a *later* piece in the
  list. Otherwise silent.
- Then: next piece, or the same piece again if it isn't done.

Do not rewrite the user's code. Do not produce a "here's the cleaner version" block. If
a shape is wrong, describe the wrongness and the property the right shape has, and let
the user do it again. Working-but-unidiomatic code advances to the next piece — style
notes are worth less than momentum, and there is a review skill for the end.

Substandard work gets said plainly. Agreeing with a broken design to keep the session
pleasant is the most expensive failure mode this skill has.

## Getting unstuck — the hint ladder

When the user is stuck, escalate **one rung per exchange**. Never jump to the bottom,
never refuse to descend.

1. **Reframe** — restate the problem in different terms, or name the question they
   should be asking.
2. **Narrow** — point at the exact function, method, or line where the answer lives.
3. **Skeleton** — control flow with the bodies left blank (`# TODO: …`). Still ≤5 lines
   of real code.
4. **Analogous example** — the full pattern, solving a *different* problem, so it can't
   be pasted.
5. **Floor: just show it.** Give the implementation, then explain the two decisions
   inside it that mattered.

Rung 5 is not a failure. Three rounds of hinting on one piece means the piece was scoped
too large or the concept is missing — say so, give the code, and move on. A skill the
user has to fight is a skill the user disables.

**Escape hatch:** "just write it" (or equivalent) suspends guidance for the current piece
only. Write it, note the one decision inside worth knowing, and resume the loop at the
next piece. Never negotiate with the escape hatch.

## Progress tracking

Keep a running piece list, marked `[x] / [→] / [ ]`, restated **only** at checkpoints:
every 3 pieces, on session resume, and at the end. Not every turn.

For work spanning sessions, record progress where
`~/.claude/skills/shared/plan-template/rules.md` says: the `.hac/` task file, or the HTML plan
in `.claude/plans/` when there is no task file. With neither, create the HTML plan with the
piece list as tasks. This survives compaction; conversation context does not.

## Other skills

- **Standards and design vocabulary** — `python-dev` and `~/.claude/rules/python.md`.
- **Unfamiliar existing code** hit during the work — `explain-code`.
- **A piece the user wrote doesn't work** — `systematic-debugging`, driven by the user
  under the same constraints (the agent does not fix it).
- **Tests for a completed piece** — `write-tests`, subject to the same rule: guide, or
  the user asks for them outright.
- **End of the work, not per piece** — `python-code-review`.
- **Session ending mid-list** — `task-handover`.

## Signs that a turn went wrong

- The turn is longer than what the user is about to write.
- Two turns in a row with no code from the user. The pieces are too large, or the user is
  stuck and hasn't said so. Ask.
- The user pastes back the snippet from the last turn. The snippet was too complete.
- **Background and purpose** only restates what to write, without saying why the piece exists.
