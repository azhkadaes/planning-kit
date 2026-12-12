---
description: Execute one task test-first
argument-hint: "<T-XX>"
---

Execute task $ARGUMENTS.

Follow the Session protocol in `AGENTS.md` exactly:
1. Read `AGENTS.md`, `docs/tasks/$ARGUMENTS.md`, and its row in `docs/08-BUILD_PLAN.md`, then only the docs and code listed under "Read first".
2. Reply with your plan (files to change, tests by AC ID, conflicts or open questions). If the brief says `Approval: plan first`, wait for my OK.
3. Write the failing tests, run them, show the failure.
4. Implement the smallest change that passes, following `docs/03-ARCHITECTURE.md`.
5. Run every gate command in `AGENTS.md` → Commands.
6. Update affected docs, then end with the Report format from `AGENTS.md`. Stop after this task.
If anything in "Stop and ask" applies, stop and report instead of guessing.
