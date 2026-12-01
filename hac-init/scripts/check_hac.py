"""Check that a branch closes its HAC task before the PR merges.

Usage:
    python check_hac.py [--branch NAME] [--key KEY] [--base REF] [--hac-dir DIR]

Exit code 0 when the task is closed (or not tracked), 1 when it is still open.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

KEY_PATTERN = re.compile(r"[A-Z][A-Z0-9]+-\d+")
TASK_LINE_PATTERN = re.compile(r"^-\s+\S+\s+(?P<key>[^\s·]+)\s+·")
MULTI_PR_TAG = "[multi-PR]"


def main(argv: list[str] | None = None) -> int:
    """Run the check and return the process exit code."""
    args = parse_args(argv)
    hac_dir = Path(args.hac_dir)
    if not hac_dir.is_dir():
        print(f"HAC check skipped: {hac_dir} does not exist.")
        return 0

    key = args.key or find_key(args.branch or current_branch())
    if key is None:
        print("HAC check skipped: no task key in the branch name.")
        return 0

    tasks_text = read_text(hac_dir / "tasks.md")
    open_lines = find_task_lines(tasks_text, key)
    if any(MULTI_PR_TAG in line for line in open_lines):
        print(f"HAC check passed: {key} is marked {MULTI_PR_TAG} and can stay open.")
        return 0

    errors = []
    if open_lines:
        errors.append(f"{key} still has a task line in {hac_dir / 'tasks.md'}.")
    errors.extend(
        f"Task file still exists: {path}" for path in find_task_files(hac_dir / "tasks", key)
    )
    was_open_on_base = bool(
        args.base and find_task_lines(read_base_text(args.base, hac_dir / "tasks.md"), key)
    )
    if was_open_on_base and not has_record(hac_dir / "log", key):
        errors.append(f"{key} was open on {args.base}, but {hac_dir / 'log'} has no record.")

    if errors:
        print(f"HAC check failed for {key}. Close the task before the PR merges:")
        for error in errors:
            print(f"  - {error}")
        print(
            "Closing: append a record to .hac/log/YYYY-MM.md, remove the task line, delete the task file."
        )
        return 1

    print(f"HAC check passed: {key} is closed or not tracked.")
    return 0


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--branch", default=os.environ.get("GITHUB_HEAD_REF") or None)
    parser.add_argument("--key", help="Task key. Default: the first key in the branch name.")
    parser.add_argument("--base", help="Base ref, for example origin/main.")
    parser.add_argument("--hac-dir", default=".hac")
    return parser.parse_args(argv)


def find_key(branch: str) -> str | None:
    """Return the first task key in a branch name, or None."""
    match = KEY_PATTERN.search(branch)
    return match.group(0) if match else None


def current_branch() -> str:
    """Return the name of the checked-out git branch."""
    result = subprocess.run(
        ["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True, check=False
    )
    return result.stdout.strip()


def read_text(path: Path) -> str:
    """Return the file text, or an empty string when the file does not exist."""
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def read_base_text(base: str, path: Path) -> str:
    """Return the file text at a git ref, or an empty string when it does not exist."""
    result = subprocess.run(
        ["git", "show", f"{base}:{path.as_posix()}"], capture_output=True, text=True, check=False
    )
    return result.stdout if result.returncode == 0 else ""


def find_task_lines(tasks_text: str, key: str) -> list[str]:
    """Return the task lines in tasks.md that belong to the key."""
    lines = []
    for line in tasks_text.splitlines():
        match = TASK_LINE_PATTERN.match(line)
        if match and match.group("key").upper() == key.upper():
            lines.append(line)
    return lines


def find_task_files(tasks_dir: Path, key: str) -> list[Path]:
    """Return the task files whose name starts with the key."""
    if not tasks_dir.is_dir():
        return []
    prefix = key.lower()
    return sorted(
        path
        for path in tasks_dir.glob("*.md")
        if path.name.lower() == f"{prefix}.md" or path.name.lower().startswith(f"{prefix}-")
    )


def has_record(log_dir: Path, key: str) -> bool:
    """Return True when a log file has a record heading for the key."""
    heading = re.compile(rf"^##\s+{re.escape(key)}\s+·", re.IGNORECASE | re.MULTILINE)
    return any(heading.search(read_text(path)) for path in log_dir.glob("*.md"))


if __name__ == "__main__":
    sys.exit(main())
