---
name: systematic-debugging
description: Root-cause-first debugging in any language. Use when investigating a bug, a failing test, unexpected behavior, or a runtime or logic error, for example when the user says "debug", "fix this bug", "why is this failing", or shares a stack trace or error log.
---

# Systematic debugging

**No fix without the root cause.** A patch at the crash site that hides the problem is not a fix. For example, `if x is None: return` where the crash happens, instead of finding where the missing data came from.

If the cause is certain from the error alone (a typo, a wrong name), fix it, note the cause in one line, and stop here.

Otherwise:

1. **Reproduce first.** Write a minimal failing test or command. Without a reproduction you cannot verify a fix, so don't go on until you have one. If you can't get one, say what you tried and what you need.
2. **Trace back to the origin.** The crash site is where bad data surfaced, not where it started. Find the first point where valid data becomes invalid.
3. **State the hypothesis before you fix.** Fill in [template.md](template.md): symptom, evidence, root cause, proposed fix. The evidence needs at least one concrete observation (a value, a log line, a condition).
4. **Make one fix at the origin.** One logical change per attempt. No unrelated refactors, no broad `except` to silence the error.
5. **Check.** The reproduction passes, the full suite passes once, and the original failing scenario works for real.

If the fix fails, go back to step 3 with a new hypothesis.

**After three failed hypotheses, stop.** Your model of the system is wrong, the design is at fault, or context is missing. Fill in [escalation_template.md](escalation_template.md) and discuss it with the user instead of trying another patch.
