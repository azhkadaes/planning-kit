# PROMPTS — standard commands for every stage

Use these exact prompts so every session behaves the same way.

- **Claude Code:** copy the files from `claude-commands/` into `.claude/commands/` in your project root once, then type `/start-task T-03`, `/review-task T-03`, etc.
- **Cursor, Codex, Copilot, others:** copy the prompt below and replace `$ARGUMENTS` with your value.

Golden rules: one task per session · start a fresh session for reviews · paste the report back into the build plan.

| Command | Stage | Use it to |
|---|---|---|
| `/plan-doc <doc file, e.g. docs/02-REQUIREMENTS.md>` | 1 Discover → 6 Plan build | Fill one planning doc by interviewing you |
| `/audit-docs` | After any doc change | Check all planning docs for gaps, contradictions and broken traceability |
| `/ready-check` | Before T-00 | Run the ready-to-code gate before the first task |
| `/plan-tests` | 5 Plan tests | Derive the test map from requirements and architecture |
| `/plan-tasks` | 6 Plan build | Break the plan into phased tasks |
| `/brief <T-XX>` | 7 Execute | Write the brief for one task |
| `/start-task <T-XX>` | 7 Execute | Execute one task test-first |
| `/fix-checks <optional: failing command or output>` | 7 Execute | Fix failing checks without weakening tests |
| `/review-task <T-XX>` | 8 Review | Review a finished task (best in a fresh session) |
| `/change <description of the change>` | 11 Change | Apply a scope or requirement change across all docs |
| `/release-check <release name or phase>` | 9 Release | Check release readiness |
| `/add-lesson <what went wrong>` | 10 Operate / any time | Turn an agent mistake into a permanent rule |
| `/resume` | Any time | Resume work in a new session |

---

## /plan-doc
*Fill one planning doc by interviewing you. Stage: 1 Discover → 6 Plan build.*

```text
Fill in `$ARGUMENTS` by interviewing me. Do not write any code.

1. Read `AGENTS.md`, `$ARGUMENTS`, and every earlier-numbered file in `docs/` that is already filled in.
2. Ask me ONE question at a time, starting with the most important empty section. For each question, give your recommended answer and why, based on what the docs already say.
3. After each answer, write it into `$ARGUMENTS` immediately, using the file's tables and ID formats exactly. Use Glossary terms only.
4. Anything I can't decide yet: add a Q- row to `docs/06-DECISIONS.md` instead of a TBD.
5. When every section is filled or marked N/A, run `python scripts/check_docs.py` and fix what it reports for this file.
6. Finish with: sections filled, Q- rows added, and anything that contradicts another doc.
```

---

## /audit-docs
*Check all planning docs for gaps, contradictions and broken traceability. Stage: After any doc change.*

```text
Audit the planning docs. Do not write code and do not change any doc yet.

1. Run `python scripts/check_docs.py` and include its output.
2. Read `AGENTS.md` and every file in `docs/`.
3. Report, as a numbered list with file + ID for each item:
   - contradictions between docs (scope, names, rules, routes, fields, states)
   - terms used that are not in the Glossary, or synonyms of Glossary terms
   - Must requirements or AC without a planned test in 07 §3 or a task in 08
   - A- rules or invariants without an enforcement mechanism or test
   - vague requirements (no measurable target, no failure case)
   - anything an agent would have to guess
4. For each item, propose the exact fix. Wait for my approval before editing.
```

---

## /ready-check
*Run the ready-to-code gate before the first task. Stage: Before T-00.*

```text
Check whether this project is ready for coding. Do not write code.

1. Run `python scripts/check_docs.py`.
2. Go through every item of the "Ready-to-code gate" in `README.md`. For each, answer PASS or FAIL with the file/ID that proves it.
3. List blocking Q- rows from `docs/06-DECISIONS.md` and the tasks they block.
4. Verdict: READY or NOT READY, followed by the shortest list of fixes needed.
```

---

## /plan-tests
*Derive the test map from requirements and architecture. Stage: 5 Plan tests.*

```text
Fill `docs/07-TEST_PLAN.md §3` (requirement → test map) and §4 (edge cases). Do not write test code yet.

1. Read `AGENTS.md`, `docs/02-REQUIREMENTS.md`, `docs/03-ARCHITECTURE.md`, `docs/04-DATA_MODEL.md`, `docs/07-TEST_PLAN.md`.
2. Add one row per AC-, BR-, I-, N- and A- ID, plus one E2E row per journey in `docs/01-PRODUCT.md`. Choose the lowest test level that can prove it (§1). Propose a concrete test file and test name. Status: Planned.
3. For each ticked edge case in 02, make sure an AC covers it; if none does, propose a new AC (marked Proposed) instead of inventing behavior.
4. Show me the table and the proposed ACs. Write them only after I approve.
```

---

## /plan-tasks
*Break the plan into phased tasks. Stage: 6 Plan build.*

```text
Fill the Phases and Tasks tables in `docs/08-BUILD_PLAN.md`. Do not write code.

1. Read `AGENTS.md` and all of `docs/`.
2. Keep T-00 (test harness + CI) and T-01 (architecture smoke test) first.
3. Then create tasks that each deliver one reviewable, verifiable slice (ideally under ~300 changed lines), ordered by dependency and risk. Every task lists: Covers (IDs), Depends on (T-/D-/Q-), Must not touch, Evidence (test names from 07 §3).
4. Every Must requirement must appear in at least one task; show a coverage list at the end.
5. Flag tasks blocked by an open Q-. Wait for approval before writing.
```

---

## /brief
*Write the brief for one task. Stage: 7 Execute.*

```text
Create `docs/tasks/$ARGUMENTS.md` from `docs/tasks/TASK-TEMPLATE.md` for task $ARGUMENTS in `docs/08-BUILD_PLAN.md`. Do not write code.

1. Read `AGENTS.md`, the task row, and every doc section the task's IDs point to. Inspect the current code the task touches.
2. Fill every field. "Read first" must name exact doc sections and exact code files/symbols. "Tests to write first" must use the test names from `docs/07-TEST_PLAN.md §3`.
3. Fill "Before handing off" honestly: mark any item that is not true and say why.
4. Show me the brief.
```

---

## /start-task
*Execute one task test-first. Stage: 7 Execute.*

```text
Execute task $ARGUMENTS.

Follow the Session protocol in `AGENTS.md` exactly:
1. Read `AGENTS.md`, `docs/tasks/$ARGUMENTS.md`, and its row in `docs/08-BUILD_PLAN.md`, then only the docs and code listed under "Read first".
2. Reply with your plan (files to change, tests by AC ID, conflicts or open questions). If the brief says `Approval: plan first`, wait for my OK.
3. Write the failing tests, run them, show the failure.
4. Implement the smallest change that passes, following `docs/03-ARCHITECTURE.md`.
5. Run every gate command in `AGENTS.md` → Commands.
6. Update affected docs, then end with the Report format from `AGENTS.md`. Stop after this task.
If anything in "Stop and ask" applies, stop and report instead of guessing.
```

---

## /fix-checks
*Fix failing checks without weakening tests. Stage: 7 Execute.*

```text
Some checks are failing. $ARGUMENTS

1. Run the failing command(s) and read the full output.
2. For each failure, say whether it comes from the current task's change or existed before (`docs/08-BUILD_PLAN.md` → Known failures).
3. Fix only failures caused by the current task, by changing the implementation. Never skip, delete, loosen or rewrite a test or an AC. If a test itself looks wrong, stop and explain why instead of editing it.
4. Re-run only the failing checks after each fix, then the full gate once at the end.
5. Report using the Report format in `AGENTS.md`.
```

---

## /review-task
*Review a finished task (best in a fresh session). Stage: 8 Review.*

```text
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
```

---

## /change
*Apply a scope or requirement change across all docs. Stage: 11 Change.*

```text
Requested change: $ARGUMENTS

Follow `docs/09-RELEASE_AND_OPS.md §6`. Do not write code.
1. Read `AGENTS.md` and all of `docs/`.
2. Add a Q- row in `docs/06-DECISIONS.md` describing the change, options and consequences.
3. List every affected ID and file in this order: 01/02 → 03/04/05 → 07 → 08, and which existing tasks or tests become invalid.
4. Show me the exact proposed edits. After I approve, record the D- decision, apply all edits together, add a spec-sync log row, and run `python scripts/check_docs.py`.
```

---

## /release-check
*Check release readiness. Stage: 9 Release.*

```text
Prepare release $ARGUMENTS. Do not deploy.

1. Read `AGENTS.md`, `docs/07-TEST_PLAN.md §6–8`, `docs/08-BUILD_PLAN.md`, `docs/09-RELEASE_AND_OPS.md`.
2. Confirm the phase exit criteria and the release test gate; run every automated check and include results.
3. Go through the release checklist (§3) and score the readiness table (§4) with evidence. Mark anything at 0 as a blocker.
4. Write out the rollback plan steps and the post-deploy smoke test.
5. Verdict: GO or NO-GO with blockers. Deploying stays with me.
```

---

## /add-lesson
*Turn an agent mistake into a permanent rule. Stage: 10 Operate / any time.*

```text
An agent made this mistake: $ARGUMENTS

1. Find the root cause: missing doc, vague doc, missing check, or ignored rule.
2. Propose (a) one line for `AGENTS.md` → Lessons in the form `[date] [what went wrong] → [rule]`, and (b) if possible an automated check (lint rule, architecture test, test case) that would catch it next time.
3. Apply after my approval. If you add an automated check, say so so the lesson line can later be removed.
```

---

## /resume
*Resume work in a new session. Stage: Any time.*

```text
Resume work on this project.

1. Read `AGENTS.md`, `docs/08-BUILD_PLAN.md`, and open Q- rows in `docs/06-DECISIONS.md`.
2. Run `git status` and `git log --oneline -10`.
3. Tell me: current phase, the task in progress and its state, uncommitted changes, failing checks if any, open questions blocking work, and the next task you recommend. Do not change anything yet.
```
