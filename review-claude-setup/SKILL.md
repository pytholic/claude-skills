---
name: review-claude-setup
description: Reviews recent auto memories and the user's corrections in past sessions, then proposes exact updates to the global CLAUDE.md, personal skills, settings, or project CLAUDE.md files. Applies only the items the user picks. Use for the periodic setup review, or when the user says "review my setup", "monthly review", "what did I teach you this month", "promote my memories", or "update my skills from my feedback".
---

# Review Claude setup

Auto memory is local to one machine and goes stale. This review turns what is worth keeping into rules in files that are backed up. Everything else stays in auto memory or is dropped. It covers what the user taught; for dated or conflicting instructions, suggest `/doctor prompt-audit`.

The review is read-only until the user picks items. Do not edit, delete, commit, or push before that.

## 1. Set the window

Use the date the user names. Otherwise, use the date of the last review commit:

```bash
git -C ~/.claude log -1 --format=%cs --grep='^Setup review'
```

With no earlier review, use the last 30 days. State the window in one line.

## 2. Gather

Read only what changed in the window.

1. **Memories.** Read each file:
   ```bash
   find ~/.claude/projects/*/memory -name '*.md' ! -name MEMORY.md -newermt <date>
   ```
2. **Corrections in transcripts.** Extract the user's own messages to the session scratchpad. Never write them into a repo.
   ```bash
   find ~/.claude/projects -mindepth 2 -maxdepth 2 -name '*.jsonl' -newermt <date> -print0 |
   while IFS= read -r -d '' f; do
     jq -r --arg p "$(basename "$(dirname "$f")")" '
       select(.type=="user" and (.isMeta|not) and (.isCompactSummary|not))
       | (.message.content | if type=="string" then . else (map(select(.type=="text").text) | join(" ")) end) as $t
       | select($t != "" and ($t | startswith("<") | not))
       | "\(.timestamp[0:10]) \($p) | \($t | gsub("\n"; " ") | .[0:400])"' "$f"
   done > <scratchpad>/user-messages.txt
   ```
   Then search it for corrections, and read each match in full:
   ```bash
   grep -inE "\b(don't|do not|stop|never|always|instead|i said|i told you|why did you|not what i|wrong|again|from now on|prefer)\b" <scratchpad>/user-messages.txt
   ```
   Skip pasted text, task briefs, and one-off answers. Keep corrections of how you work.
3. **Current setup.** Read `~/.claude/CLAUDE.md`, `~/.claude/rules/*.md`, the frontmatter of each `~/.claude/skills/*/SKILL.md`, and the hooks and permissions in `~/.claude/settings.json`. You need these to find duplicates and the right section.

## 3. Decide each candidate

Group the same lesson from different sources into one candidate, and count the evidence. Walk the minimality ladder first: a lesson that appeared once, is already covered, or is about one finished task needs no rule.

| The lesson is… | Target |
|---|---|
| Already covered | No change. Name the line that covers it. |
| General, for any project | Global `~/.claude/CLAUDE.md`, in the section it fits. Keep that file short: it loads in every session |
| About Python code only | `~/.claude/rules/python.md` |
| About one workflow | That skill's `SKILL.md` |
| Something that must be enforced, not remembered | A hook or permission in `~/.claude/settings.json` |
| About one repo, and fine for its team to read | That repo's `CLAUDE.md` or `.hac/decisions.md` |
| A personal work note (hosts, internal paths, plans) | A company-owned private place the user chooses. Never a personal repo. |
| Stale, one-off, or contradicted by a newer correction | Drop |

Rules for every proposal:

- Prefer changing an existing line over adding a new one.
- Write the exact text to add, in the style of the target file.
- The skills repo is public. A proposal for a skill must contain no company name, host, URL, ticket key, internal path, or personal data. Generalize it, or move it to another target.
- A conflict with an existing rule is a question for the user, not an edit.

## 4. Present and stop

```
**Window:** <from> to <today> · <N> memories, <N> sessions read

| # | Change (exact text) | Target | Evidence |
|---|---|---|---|
| 1 | <text> | `CLAUDE.md`, Verification | 3 corrections, 1 memory |

**No change:** <lesson> (covered by <file>, <section>) · …
**Questions:** <conflicts, if any>
```

Then ask which numbers to apply, and end the turn.

## 5. Apply the picked items

- One Edit for each item, with the exact text the user approved.
- A change to `settings.json` needs its own yes, even if the item was picked.
- If you add, rename, or remove a skill, also update `skills/README.md` and `skills/.claude-plugin/marketplace.json`.
- If you change `CLAUDE.md`, a file in `rules/`, or the minimality ladder, run `~/.claude/scripts/sync_editor_rules.py`.
- Do not edit or delete memory files. List the memories that the new rules now cover, and let the user decide whether to delete them.
- Show `git diff` for `~/.claude` and for `~/.claude/skills`.

## 6. Commit after the user says yes

1. In `~/.claude/skills`, commit the skill changes, if any.
2. In `~/.claude`, stage the changed files and the `skills` pointer by path. Commit with the subject `Setup review <YYYY-MM-DD>: <short summary>`. Step 1 uses this subject to find the next window.
3. Do not push until the user says so.
