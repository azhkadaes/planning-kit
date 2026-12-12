---
description: Fix failing checks without weakening tests
argument-hint: "<optional: failing command or output>"
---

Some checks are failing. $ARGUMENTS

1. Run the failing command(s) and read the full output.
2. For each failure, say whether it comes from the current task's change or existed before (`docs/08-BUILD_PLAN.md` → Known failures).
3. Fix only failures caused by the current task, by changing the implementation. Never skip, delete, loosen or rewrite a test or an AC. If a test itself looks wrong, stop and explain why instead of editing it.
4. Re-run only the failing checks after each fix, then the full gate once at the end.
5. Report using the Report format in `AGENTS.md`.
