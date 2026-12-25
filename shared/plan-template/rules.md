# Rules for HTML plan files

**Create.** Copy the template with `cp ~/.claude/skills/shared/plan-template/plan.html <plan-path>.html`, read the copy, then replace its `<!-- PLAN CONTENT -->` marker with the plan in one Edit. Never retype the template's styles or script. The template's top comment lists the markup. `plan.example.html` in the same folder is a filled example.

**Steps.** Every actionable step and every verification check is a checkbox task with a unique `data-id`.

**Progress has one home.**

- **The project has a `.hac/` task file for this work:** track progress in the task file only. The HTML plan holds the design. Add a callout in the plan that names the task file, and keep only the plan's status and "Updated" date current.
- **No `.hac/` task file:** the HTML plan is the record. As steps finish, add `checked` to their checkbox and update the status and the "Updated" date.

**Plan mode** lets you write only the `.md` file it names, and its approval screen shows that file. Right after approval, before any code change, create `<same-name>.html` beside it from the template. From then on, don't update the `.md`.
