# HAC CI check

`scripts/check_hac.py` in this skill checks that a PR closes its task. It uses only
the Python standard library.

For a PR, the script gets the key from the branch name (for example `MOPS-2570` in
`MOPS-2570` or `feat/MOPS-2570-empty-images`). Then:

- **Pass** if the task line has `[multi-PR]`. The task can stay open.
- **Fail** if the key still has a task line in `tasks.md`.
- **Fail** if a task file for the key still exists in `tasks/`.
- **Fail** if the task was open on the base branch and no record with the key
  exists in `log/`.
- **Pass** in all other cases, for example a branch with no key, or a small fix that
  HAC never tracked.

To install it in a project:

1. Copy `scripts/check_hac.py` to the project (for example `scripts/ci/check_hac.py`).
2. Add a CI job that runs it on pull requests. GitHub Actions example:

   ```yaml
   hac-check:
     if: github.event_name == 'pull_request'
     runs-on: ubuntu-latest
     steps:
       - uses: actions/checkout@v4
         with:
           fetch-depth: 0
       - uses: actions/setup-python@v5
         with:
           python-version: "3.12"
       - run: >
           python scripts/ci/check_hac.py
           --branch "${{ github.head_ref }}"
           --base "origin/${{ github.base_ref }}"
   ```

3. If the project has a CI job that already lints `.hac/`, add the step there.
   If CI runs only on some paths, make sure the HAC check runs on every PR.

Run it locally before `gh pr create`:

```bash
python scripts/ci/check_hac.py --base origin/main
```
