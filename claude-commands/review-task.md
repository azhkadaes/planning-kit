---
description: Review a finished task (best in a fresh session)
argument-hint: "<T-XX>"
---

Review the changes for task $ARGUMENTS. Do not modify code.

1. Read `AGENTS.md`, `docs/tasks/$ARGUMENTS.md`, `docs/09-RELEASE_AND_OPS.md §1`, and the diff (`git diff [base-branch]...HEAD`).
2. Check and report PASS/FAIL with file:line evidence for:
   - each AC in the brief is implemented and has a test that would fail without the change
   - nothing outside the task scope or in the non-goals list was added
   - code sits where "Where does X go?" says; no parallel duplicates; A- rules hold
   - no new dependency, enum, field, route or token without a D- decision
   - no test skipped, deleted or loosened; no hard-coded secrets or tokens
   - affected docs were updated
3. Run the gate commands and include results.
4. Verdict: APPROVE or CHANGES NEEDED, with a numbered list of required changes.
