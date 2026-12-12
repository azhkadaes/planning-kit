---
description: Break the plan into phased tasks
---

Fill the Phases and Tasks tables in `docs/08-BUILD_PLAN.md`. Do not write code.

1. Read `AGENTS.md` and all of `docs/`.
2. Keep T-00 (test harness + CI) and T-01 (architecture smoke test) first.
3. Then create tasks that each deliver one reviewable, verifiable slice (ideally under ~300 changed lines), ordered by dependency and risk. Every task lists: Covers (IDs), Depends on (T-/D-/Q-), Must not touch, Evidence (test names from 07 §3).
4. Every Must requirement must appear in at least one task; show a coverage list at the end.
5. Flag tasks blocked by an open Q-. Wait for approval before writing.
