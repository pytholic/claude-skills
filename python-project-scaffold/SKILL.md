---
name: python-project-scaffold
description: Scaffolds a new Python project from the template repo pytholic/template-python-project (uv, ruff, pyright, pytest, prek, HAC). Use when the user asks for a new project, to set up or initialize a Python project, to create a repo, a project template, or boilerplate setup.
---

# Python Project Scaffold

Start every new Python project from the template repo. Do not write tooling files from memory.

**Template:** https://github.com/pytholic/template-python-project

The template is the only source of truth for tooling: `pyproject.toml`, `Makefile`,
`.pre-commit-config.yaml`, `.yamllint`, CI workflows, `CLAUDE.md`, `.gitignore`,
`.env.sample`. If a tooling file must change for all projects, change the template, not
this skill.

---

## Triage

- **Library or application:** use this skill.
- **Script or experiment** (one file): do not use this skill. A `.py` file and a small
  `pyproject.toml` are enough.

---

## Step 1: Ask

Always ask the user these questions and wait for the answers before you create files:

1. Repo name (kebab-case) and package name (snake_case)
2. One-line description
3. Runtime dependencies, if known
4. Extras: docs (mkdocs), Docker, or none
5. Create a GitHub repo now, or only a local folder?

Ask even when the request already gives some answers. Show those answers as suggested values and get a confirmation. Do not go to Step 2 until the user confirms the names.

Use the template defaults for everything else. Do not ask about them.

---

## Step 2: Copy the template

GitHub repo:

```bash
gh repo create <owner>/<repo-name> --template pytholic/template-python-project --private --clone
```

Local folder only:

```bash
git clone --depth 1 https://github.com/pytholic/template-python-project <repo-name> \
  && rm -rf <repo-name>/.git && git -C <repo-name> init
```

---

## Step 3: Rename

Replace `my_project` with the package name and `my-project` with the repo name in:

- `pyproject.toml`: project name, wheel package path, version-file path
- `src/my_project/`: rename the folder
- `Makefile`: `PACKAGE`
- `CLAUDE.md` and `README.md`

Then:

- Write the description in `pyproject.toml`, `README.md` and the "Project" section of `CLAUDE.md`.
- Delete the example function in `src/<package>/__init__.py` and `tests/unit/test_example.py`.
- Check that no `my_project` or `my-project` is left: `grep -rn "my.project" .`

---

## Step 4: Add only what this project needs

- Runtime dependencies: `uv add <package>`
- Async code: `uv add --group dev pytest-asyncio`, and set `asyncio_mode = "auto"` in
  `[tool.pytest.ini_options]`.
- Applications: add `main.py` at the root.
- Secrets: add the variable names to `.env.sample`.
- Docs or Docker: add them only if the user asked in Step 1.

Start flat. Do not create `core/`, `services/` or `infrastructure/` folders in advance.

---

## Step 5: HAC

Run the `hac-init` skill. Do not copy HAC templates into this skill.

---

## Step 6: Check

```bash
make setup     # installs dependencies and prek git hooks
make check     # prek hooks, pyright, pytest
```

Both must pass. Fix any failure before you report that the scaffold is done.

---

## Step 7: First commit

The `no-commit-to-branch` hook blocks commits to `main`.

- New empty repo: make the first commit with `SKIP=no-commit-to-branch git commit ...`
  on `main`, or commit on a `setup` branch and open a pull request. Ask the user which.
- Do not turn off the hook in the config.

---

## Rules

- Tooling comes from the template. Do not add, remove or "improve" tooling files here.
- Git hooks: use `prek`, never `pre-commit`.
- Use `uv`, not `pip` or `poetry`. All config stays in `pyproject.toml`.
- Package goes in `src/<package>/`.
- Tests go in `tests/unit/` and `tests/integration/`.
