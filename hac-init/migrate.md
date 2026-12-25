# HAC migration — old layout to new layout

Read this file only when a project still uses the old HAC layout.
The formats are in `SKILL.md` and the templates are in `templates.md`. Use them for every file you write.

The old layout has `status.md`, a master index in `README.md`, and a task file for
every task, finished or not. Do the migration on a new branch, in one PR.

1. **Make an inventory.** List every task file, every row in `status.md`, every
   parked idea, and every row in the `README.md` master index.
2. **Find tasks that are finished but still marked open.** For each open row, search
   `main` for a merged commit with the key:
   ```bash
   git log -1 --format='%h %ad %s' --date=short --grep='MOPS-2570' origin/main
   ```
   A match in another ticket's commit message is not proof. Show the user a table
   (key, status, matched commit) and ask which tasks to close. Do not close them
   without an answer.
3. **Distill finished tasks.** For each finished task, write a record into the log
   file of the month in which it finished (the done date in the old index, else
   the date of the merged commit). A finished task with no task file gets a short
   record from its index row: heading, metadata line, Goal, Outcome.
4. **Move open tasks.** Each open row becomes a task line in `tasks.md`. Keep its
   task file in `tasks/`, but remove the status table from the file (the status
   lives in the task line now). Each parked idea becomes a 🔵 task line.
5. **Clean up.** Delete the task files of finished tasks. Delete `status.md`.
   Replace `.hac/README.md` with the new template. Remove the decisions table from
   `README.md` (the quick-reference table in `decisions.md` stays).
6. **Install.** Add the `.gitattributes` line, the CI check, and the new
   project `CLAUDE.md` section.
7. **Fix references.** Search the repo for `status.md`, `.hac/README.md`, and
   "master index" (docs, `CLAUDE.md`, CI path filters, lint config). Update each one.
8. **Report.** Give the user counts (records written, tasks still open, files
   deleted) and the list of tasks you closed with their evidence.

Records from a migration keep their original done date. All records go in one PR,
so the large diff is a one-time cost.
