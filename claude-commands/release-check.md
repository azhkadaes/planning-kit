---
description: Check release readiness
argument-hint: "<release name or phase>"
---

Prepare release $ARGUMENTS. Do not deploy.

1. Read `AGENTS.md`, `docs/07-TEST_PLAN.md §6–8`, `docs/08-BUILD_PLAN.md`, `docs/09-RELEASE_AND_OPS.md`.
2. Confirm the phase exit criteria and the release test gate; run every automated check and include results.
3. Go through the release checklist (§3) and score the readiness table (§4) with evidence. Mark anything at 0 as a blocker.
4. Write out the rollback plan steps and the post-deploy smoke test.
5. Verdict: GO or NO-GO with blockers. Deploying stays with me.
