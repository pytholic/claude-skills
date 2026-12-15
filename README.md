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
| `codebase-research` | Navigate and map codebases — find symbols, trace dependencies, answer architecture questions |
| `explain-code` | Step-by-step walkthroughs with analogies and diagrams, depth matched to the question |
| `notion-cli` | Notion pages and databases via the `ntn` CLI or the Notion MCP, whichever is cheaper for the job |
| `playwright-cli` | Browser automation and Playwright test workflows |
| `python-dev` | Planning-first Python development with Python 3.14+, ruff, pyright, pytest, pyproject.toml |
| `systematic-debugging` | Four-phase debugging: reproduce → isolate → root cause → fix |
| `task-handover` | Structured HANDOVER.md for cold-start session resumption |
| `catch-up` | Read-only summary of where a returning task stands — last session, status, next steps — from `.hac/`, the plan, and git |
| `write-tests` | Focused pytest coverage for critical paths, edge cases, and error handling |
| `hac-init` | Set up, use, and migrate the Human-Agent Context (`.hac/`): open tasks, monthly history log, close-before-PR CI check |
| `python-project-scaffold` | Scaffold a new Python project with production-ready tooling and structure |
| `help` | User-facing cheat sheet of all personal skills — invoke with `/help` |
| `goal-workflow` | Implement a spec fully, check each requirement off, and end with a requirement-by-requirement report |
| `interview-me` | One-question-at-a-time intent extraction for underspecified asks, until ~95% confidence |
| `pr-description` | Generate a minimal, clear PR description from the branch diff and the repo's PR template |
| `task-scope-and-spec` | Scope a loose engineering task into a tight, testable spec list. |
| `planning-and-task-decomposition` | Decompose a scoped goal into an ordered, verifiable implementation plan with checkpoints |
| `guided-implementation` | Guide you through writing the code yourself, one piece per turn — human-driven counterpart to `goal-workflow` |
| `review-claude-setup` | Periodic review: turn recent memories and corrections into exact updates to `CLAUDE.md`, skills, and settings |

## Minimality ladder (lives in CLAUDE.md)

The minimality ladder is the single test for "is this code warranted?". Its one copy is
[`shared/minimality-ladder.md`](shared/minimality-ladder.md), adapted from
[ponytail](https://github.com/DietrichGebert/ponytail) (MIT).

The skills don't carry the ladder. They point to it, and `~/.claude/CLAUDE.md` §2 imports
it with `@~/.claude/skills/shared/minimality-ladder.md`, so it loads in every session.
Edit `shared/minimality-ladder.md` only; nothing needs syncing.

Skills that use it: `python-dev` (Phase 2a), `python-code-review` (Simplicity), and
`guided-implementation` (turn contract).

**Installing these skills without my `~/.claude` setup?** Those three skills expect the
ladder in your `CLAUDE.md`. Copy `shared/minimality-ladder.md` into your own `CLAUDE.md`,
or import it with an `@path` line pointing at this file.

## HTML plans (lives in CLAUDE.md)

Plans are HTML pages instead of Markdown. Each plan has a progress sidebar, a
checklist, a reading-progress bar, sections you can fold, and light/dark mode. The template is
[`shared/plan-template/plan.html`](shared/plan-template/plan.html).
[`plan.example.html`](shared/plan-template/plan.example.html) is a filled example. Open it
in a browser to see the result.

How it works:

- Claude copies the template with `cp` and fills one marker. It never retypes the styles
  or the script, so a plan costs about the same as a Markdown plan.
- The file is the only record of progress. Claude marks a step done by adding `checked`
  to its checkbox. To mark progress yourself, ask Claude ("mark Task 2 done in the plan")
  or add `checked` by hand. Checkboxes do not react to clicks in the browser.
- A parent task shows as done when all of its sub-tasks are checked.
- `[auto]` switches the theme (auto, light, dark). `[hide]` hides the sidebar. Both settings
  apply to all plans in that browser.

Skills that use it: `planning-and-task-decomposition` (writes the plan),
`guided-implementation` and `goal-workflow` (check steps off).

**Installing these skills without my `~/.claude` setup?** The skills find the template
through your `CLAUDE.md`. Do these two steps:

1. Copy `shared/plan-template/plan.html` (and, if you like, `plan.example.html`) to a
   folder on your machine, for example `~/.claude/templates/`.
2. Add these two bullets to your `~/.claude/CLAUDE.md`. Change the path to your copy.

```markdown
- Plan files are HTML. Create one with `cp ~/.claude/templates/plan.html <plan-path>.html`, read the copy, then replace its `<!-- PLAN CONTENT -->` marker with the plan in one Edit. Never retype the template's styles or script. The template's top comment lists the markup; `plan.example.html` in the same folder is a filled example. Every actionable step and every verification check is a checkbox task with a unique `data-id`. As steps finish, add `checked` to their checkbox and update the status and the "Updated" date.
- Plan mode is the exception: it lets you write only the `.md` file it names, and its approval screen shows that file. Write that `.md` as usual. Right after approval, before any code change, create `<same-name>.html` beside it the same way. From then on, track progress in the HTML only.
```

Plans go in each project's `.claude/plans/`. If your projects do not gitignore `.claude/`,
add it to `.gitignore`, or the plans get committed.

The page needs a current browser (Safari 17.5+, Chrome 123+, Firefox 120+).

## Repo layout

```
<skill-name>/SKILL.md   one directory per skill
shared/                 the minimality ladder, imported by ~/.claude/CLAUDE.md
shared/plan-template/   the HTML plan template and a filled example
```

## Usage

Once installed, invoke a skill in Claude Code:

```
/python-dev
/systematic-debugging
/python-code-review
```

Each skill's `SKILL.md` contains the full workflow and instructions Claude follows.
