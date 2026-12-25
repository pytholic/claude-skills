---
name: catch-up
description: Summarizes where a returning task stands — what the last session did, the current status, and the next steps — from .hac/, the HTML plan, and git. Read-only. Use when the user comes back to a task and asks "where were we?", "catch me up", "remind me what we did", or "what's next?".
---

# Catch-up

The user comes back to a task after hours, days, or weeks. Give a short, correct summary so they can start work in under a minute.

This skill is read-only. Do not edit files, commit, or start the next step until the user says so.

The plan shows where the task fits. HAC shows where work stopped. Git shows what really landed.

## 1. Find the task

1. If the user named a task, match it to a task line in `.hac/tasks.md`.
2. Otherwise, look for a task key in the current branch name (for example `MOPS-2570` in `feat/MOPS-2570-empty-images`). hac-init links branches to tasks this way. If no task line has that key, the branch can be a sub-ticket of a `[multi-PR]` task. Find the parent with `grep -n '<KEY>' .hac/tasks.md .hac/tasks/*.md`.
3. Otherwise, count the 🟢 and 🔴 task lines. If there is one, use it. If there are several, ask one short question that lists them. Do not guess.

## 2. Gather the facts

The HAC file formats are in the `hac-init` skill. Read in this order, and stop when you have enough:

1. **Task line** in `.hac/tasks.md`: its status, its `next:` or `blocked:` line, and its "since" date.
2. **Task file**, from the link in the task line. Read it in full. Its newest Session log entry is the last session. Its Plan checkboxes are the record of progress. A small task has a task line only.
3. **`.claude/HANDOVER.md`**, if it exists and is newer than the task file. The `task-handover` skill writes it.
4. **Plan** in `.claude/plans/`: the one the task file names, else the newest `.html` file. Do not read the whole page. Use grep on the body only, because the template's top comment holds an example checkbox:
   ```bash
   body=$(sed '1,/^-->/d' <plan>)                                  # drop the top comment
   grep -oE 'class="pill [a-z-]+"' <<<"$body" | head -1            # plan status
   grep -c 'type="checkbox"' <<<"$body"                            # all tasks
   grep -cE 'type="checkbox"[^>]*checked' <<<"$body"               # done tasks
   grep -E 'type="checkbox"' <<<"$body" | grep -v checked | head -3   # next open tasks
   ```
   These counts are the record of progress only when there is no task file. With a task file, use the plan for the design and the overall phase. Browser clicks do not change the file.
5. **Decisions**: rows in the `.hac/decisions.md` quick-reference table dated on or after the task's "since" date.
6. **Log**: do not read `.hac/log/` in full. Search it for the key only: `grep -n -A15 '^## <KEY> ' .hac/log/*.md`. A match means the task was closed.
7. **Git**:
   ```bash
   git branch --show-current
   git status -s
   git diff --stat
   git log --oneline -15
   git stash list
   gh pr list --author @me
   ```

If there is no `.hac/` and no plan, use `.claude/HANDOVER.md`, the project `CLAUDE.md`, and git, and say that the HAC trail is missing.

## 3. Reconcile

- A step that git shows as done, but the progress record does not mark: report it done, and say the record is stale.
- A step that the progress record marks done, with no trace in git: say so.
- A task line that is still open, but has a log record or a merged PR: say it was not closed.
- Do not fill gaps with guesses. Say what is unknown.

## 4. Output

Keep it to about 15 lines. Write outcomes, not activity ("auth middleware merged", not "we worked on auth"). No preamble.

```
**Task:** <key · title> — <phase or step in the plan>
**Progress:** <done>/<all> steps done (from the task file, else the plan)
**Last session (<date>):**
- <2–4 outcomes>
**Status:** 🟢 active | 🔴 blocked: <why> — <what is done, what is half-done>
**Next:**
1. <first concrete step: file, function, or command>
2. <then …>   (3 at most; take them from `next:`, the task file, then the plan order)
**Heads-up:** <only if any: stale plan, uncommitted changes, stash, open decision, task done but not closed>
Sources: <files and commands used>
```

End with "Start on step 1?" and wait.

## 5. After the summary

Act only on what the user asks:

- **Sync the record:** mark the done steps where `~/.claude/skills/shared/plan-template/rules.md` says progress is tracked.
- **Close the task:** follow `hac-init` workflow E. Close the task before the PR opens.
