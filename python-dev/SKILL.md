---
name: python-dev
description: Planning-first Python development with my design and implementation preferences. Use when implementing a Python feature or module, refactoring, or making a Python design or architecture decision. For setting up a new project, use python-project-scaffold instead.
---

# Python development

Match the planning depth to the size of the change:

- **Small change** (bug fix, single function, config tweak): implement directly.
- **Medium feature** (new module, endpoint, or service): state the goal, inputs and outputs, constraints, edge cases and acceptance criteria in a few lines. Pick the design, then implement.
- **Large feature or new subsystem:** work top-down with me: high-level design first, then components, then code.

Before the first line of Python, read `~/.claude/rules/python.md` if it is not in your context. It holds the docstring, naming, helper-order and type-check conventions.

## Design preferences

Walk the minimality ladder first (`~/.claude/skills/shared/minimality-ladder.md`). Rungs 1–6 mean there is no architecture decision to make. At rung 7:

- Start with a plain function. Use a class only for state or a lifecycle.
- Use a pattern only for a problem that exists now: a Protocol-based strategy for 2+ interchangeable behaviors, an adapter at an external boundary, a factory for 3+ creation paths, injection where a real alternative or a test double exists.
- Protocols over ABCs when no shared implementation is needed.
- A single module is right until the package earns more structure. When it does:

  ```
  package/
  ├── __init__.py          # Public API: re-exports only
  ├── core/                # protocols.py, entities.py, exceptions.py
  ├── services/            # Business logic and orchestration
  ├── infrastructure/      # External adapters (DB, API clients, file I/O)
  └── config.py
  ```

  Dependencies flow inward: infrastructure → services → core. Core never imports from infrastructure.

## Implementation preferences

- Type hints on every public interface, in Python 3.14+ syntax unless the project sets another version.
- Flat over nested: use early returns. Past about 30 lines, a function usually does more than one job.
- Domain-specific exceptions live in the package's exceptions module. Never catch `Exception` to silence an error.
- Validate at system boundaries: user input, external API responses, file reads.
- Declare dependencies in `pyproject.toml` with version bounds (`>=2.0.0,<3.0.0`), with runtime, dev and docs groups separate.

## Finish

`ruff check` and `pyright` pass on the changed files, and new behavior has passing tests (`write-tests`). Then run the changed behavior once for real, with the project's `verify` skill if it has one. Report the design choice and its main tradeoff in a few lines.
