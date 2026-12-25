---
name: python-code-review
description: Reviews Python changes for correctness, security, simplicity, and my coding conventions, and gives a verdict. Use when the user asks for a review of a diff, branch, PR, or files, including quick or casual asks ("quick review", "check this over", "does this look OK"), or as the review step of an implement-test-review request.
context: fork
agent: general-purpose
allowed-tools: Read, Grep, Glob, Bash
---

# Python code review

Review the change against the way I write code: get the job done, use modern best practices, keep it simple. Correctness comes first, then simplicity, then conventions.

## Gather context

1. Find the change: `git diff` (unstaged), `git diff --cached` (staged), or `git diff <base>...HEAD` for a branch. If the user named files or a PR, review those instead.
2. Read the project's `CLAUDE.md` and `pyproject.toml`, `~/.claude/rules/python.md` (my conventions), and `~/.claude/skills/shared/minimality-ladder.md`.
3. Read each changed file in full, plus the callers of any changed public interface.
4. Run `ruff check`, `ruff format --check`, the project's type checker, and the tests that cover the change when they are quick. Use the real output. If a tool isn't available, say so. Ignore stub warnings for external dependencies.

## What to look for

- **Correctness and security.** Bugs, errors swallowed or reduced to a log line, unvalidated input at a boundary, resources left open on the error path, an interface that no longer matches its Protocol or callers, async mistakes, secrets in code. Look closely at `if`/`elif`/`match` branches that are correct only by accident.
- **Simplicity.** Judge every added abstraction, parameter and config option against the minimality ladder, and name the rung that should have caught it. The rung name is the finding. Never flag the ladder's never-traded-away items as over-engineering. Also flag a pattern with no concrete problem, inheritance where composition works, and logic duplicated at 3+ sites (not intentional similarity in tests). Give the simpler form in one line.
- **My conventions** in `~/.claude/rules/python.md`: naming prefixes, file roles, helper order, docstrings and comments (changed lines only), test names. Don't ask for comments on code that already reads clearly.
- **Tests.** New or changed behavior has tests that would fail without the change, and they cover edge cases and error paths. `pytest.param(..., id=...)`, never bare tuples. `mocker` from pytest-mock, and mocks only at boundaries. `conftest.py` fixtures are never imported. Flag tests that catch no real bug.

A function past about 30 lines is a suggestion, not a defect.

## Report

```
## Review Summary

**Scope**: [files reviewed, lines changed]
**Verdict**: APPROVE | REQUEST_CHANGES | COMMENT

## Critical (must fix)
- [file:line] Issue → Suggested fix

## Warnings (should fix)
- [file:line] Issue → Suggested fix

## Suggestions (consider)
- [file:line] Improvement

## What's Good
- 1–3 short points
```

- Review every changed file, and only the changed code. Mention an existing issue only when the change makes it worse.
- Report everything that could cause incorrect behavior, a test failure, a security issue, or a misleading result, and let the tiers do the filtering. Leave out formatting that ruff fixes and pure preference.
- Give the exact file and line, the input that breaks it, and the fix. If nothing is wrong, say so.
