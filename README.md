# claude-skills

Personal Claude Code skill library — specialized workflows for Python development, debugging, code review, planning, and more.

## Install

First, add the marketplace (one-time setup):

```
/plugin marketplace add pytholic/claude-skills
```

Then install all skills at once:

```
/plugin install all@pytholic-skills
```

Or install a single skill:

```
/plugin install python-dev@pytholic-skills
```

Replace `python-dev` with any skill name from the table below.

### Update
```
# 1. Refresh the marketplace to pick up new versions (one-time per update)
/plugin marketplace update pytholic-skills

# 2. Reinstall to pull the latest version of the skill
/plugin install hac-init@pytholic-skills
```

## Available skills

| Skill | Description |
|---|---|
| `python-code-review` | Review of Python changes for correctness, security, simplicity, and my conventions, with a verdict |
| `explain-code` | Step-by-step walkthroughs with analogies and diagrams, depth matched to the question |
| `confluence-editing` | Edit a Confluence page without damaging macros, panels, or inline comments |
| `notion-cli` | Notion pages and databases via the `ntn` CLI or the Notion MCP, whichever is cheaper for the job |
| `playwright-cli` | Browser automation and Playwright test workflows |
| `python-dev` | Planning-first Python development with my design and implementation preferences |
| `systematic-debugging` | Root-cause-first debugging: reproduce → trace → hypothesis → one fix, and stop after three failures |
| `task-handover` | Structured HANDOVER.md for cold-start session resumption |
| `catch-up` | Read-only summary of where a returning task stands — last session, status, next steps — from `.hac/`, the plan, and git |
| `write-tests` | Focused pytest coverage for critical paths, edge cases, and error handling |
| `hac-init` | Set up, use, and migrate the Human-Agent Context (`.hac/`): open tasks, monthly history log, close-before-PR CI check |
| `python-project-scaffold` | Scaffold a new Python project with production-ready tooling and structure |
| `pr-description` | Generate a minimal, clear PR description from the branch diff and the repo's PR template |
| `task-scope-and-spec` | Scope a loose engineering task into a tight, testable spec list. |
| `planning-and-task-decomposition` | Decompose a scoped goal into an ordered, verifiable implementation plan with checkpoints |
| `guided-implementation` | Guide you through writing the code yourself, one piece per turn |
| `review-claude-setup` | Periodic review: turn recent memories and corrections into exact updates to `CLAUDE.md`, rules, skills, and settings |

## Minimality ladder and Python conventions

The minimality ladder is the single test for "is this code warranted?". Its one copy is
[`shared/minimality-ladder.md`](shared/minimality-ladder.md), adapted from
[ponytail](https://github.com/DietrichGebert/ponytail) (MIT).

The skills don't carry the ladder. They point to it, and `~/.claude/CLAUDE.md` imports
it with `@~/.claude/skills/shared/minimality-ladder.md`, so it loads in every session.
Edit `shared/minimality-ladder.md` only; nothing needs syncing.

Skills that use it: `python-dev`, `python-code-review`, and `guided-implementation`.

My Python conventions (naming, docstrings, comments, tests) live in `~/.claude/rules/python.md`,
in the [claude-config](https://github.com/pytholic/claude-config) repo. The same three skills read it.

**Installing these skills without my `~/.claude` setup?** Copy `shared/minimality-ladder.md`
to `~/.claude/skills/shared/`, and write your own conventions in `~/.claude/rules/python.md`.

## HTML plans

Plans are HTML pages instead of Markdown. Each plan has a progress sidebar, a
checklist, a reading-progress bar, sections you can fold, and light/dark mode. The template is
[`shared/plan-template/plan.html`](shared/plan-template/plan.html).
[`plan.example.html`](shared/plan-template/plan.example.html) is a filled example. Open it
in a browser to see the result.

How it works:

- Claude copies the template with `cp` and fills one marker. It never retypes the styles
  or the script, so a plan costs about the same as a Markdown plan.
- Without a `.hac/` task file, the plan is the record of progress. Claude marks a step done by
  adding `checked` to its checkbox. With a task file, progress stays there and the plan holds the design. To mark progress yourself, ask Claude ("mark Task 2 done in the plan")
  or add `checked` by hand. Checkboxes do not react to clicks in the browser.
- A parent task shows as done when all of its sub-tasks are checked.
- `[auto]` switches the theme (auto, light, dark). `[hide]` hides the sidebar. Both settings
  apply to all plans in that browser.

The rules are in [`shared/plan-template/rules.md`](shared/plan-template/rules.md).

Skills that use it: `planning-and-task-decomposition` (writes the plan),
`guided-implementation` and `catch-up` (read or update progress).

**Installing these skills without my `~/.claude` setup?** Copy `shared/plan-template/` to
`~/.claude/skills/shared/plan-template/`, and add this line to your `~/.claude/CLAUDE.md`:

```markdown
- Plans are HTML files in the project's `.claude/plans/`. Before you create or update one, read `~/.claude/skills/shared/plan-template/rules.md`.
```

Plans go in each project's `.claude/plans/`. If your projects do not gitignore `.claude/`,
add it to `.gitignore`, or the plans get committed.

The page needs a current browser (Safari 17.5+, Chrome 123+, Firefox 120+).

## Repo layout

```
<skill-name>/SKILL.md   one directory per skill
shared/                 the minimality ladder, imported by ~/.claude/CLAUDE.md
shared/plan-template/   the HTML plan template, its rules, and a filled example
```

## Usage

Once installed, invoke a skill in Claude Code:

```
/python-dev
/systematic-debugging
/python-code-review
```

Each skill's `SKILL.md` contains the full workflow and instructions Claude follows.
