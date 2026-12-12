# 08 · Build plan

> **AGENT INSTRUCTIONS**
> - **Read when:** At the start of every session, to find your task row and its dependencies.
> - **Must:** Work on exactly one task. Never start a task whose *Depends on* items are not done or whose decisions are open.
> - **Must:** Never touch anything listed in *Must not touch*.
> - **Must:** Use only the commands in *Execution baseline*; if one fails for an environment reason, report it rather than work around it.
> - **May edit:** Tick your task's checkbox and fill *Evidence* only after the human accepts the work.

<!-- Architecture controls build order. Phase 1 proves the architecture; each later task is one
reviewable, verifiable slice. Fill real commands before handing anything to an agent. -->

## Execution baseline
| Item | Value |
|---|---|
| Repo / base branch | [..] |
| Setup | `[cmd]` |
| Env vars (names only) | [..] |
| Local services / emulators | [..] |
| Seed test data | `[cmd]` |
| Checks | test `[cmd]` · lint `[cmd]` · typecheck `[cmd]` · arch tests `[cmd]` · build `[cmd]` · UI audit `[cmd]` |
| Known failures before we start | [List with evidence, so the agent doesn't "fix" or blame them] |

## Phases
| Phase | Goal | Exit criteria |
|---|---|---|
| B001 | Foundation + test harness + architecture smoke test | CI runs static/unit/integration/arch/E2E smoke; smoke path green |
| B002 | [Core data layer] | [..] |
| B003 | [First real user journey] | [..] |

## Tasks
| ✓ | Task | Deliverable | Covers | Depends on | Must not touch | Evidence |
|---|---|---|---|---|---|---|
| [ ] | T-00 | Test harness: runners, test DB/emulator, seed, CI pipeline | 07 §1–2, §6 | none | [..] | [CI run link] |
| [ ] | T-01 | Thin end-to-end slice through every layer | A-01…, smoke test | T-00 | [..] | [test name + output] |
| [ ] | T-02 | [..] | R-01, AC-01, AC-02 | T-01, D-01 | [..] | [..] |

## Task workflow (every task)
1. Copy `tasks/TASK-TEMPLATE.md` → `tasks/T-XX.md`, fill it, check "Before handing off".
2. Agent writes failing tests from the task's AC (`07-TEST_PLAN.md §5`), then implements.
3. Agent runs the per-PR gate and fills "Report back".
4. Review and merge per `09-RELEASE_AND_OPS.md §1`. Tick the task here; update the test map status in 07.
5. If the agent made a mistake worth preventing, add a line to `AGENTS.md` → Lessons.

## Tests
Strategy, environments, data, gates and the requirement → test map live in `07-TEST_PLAN.md`. Each task row above must list the test names it adds in "Evidence".

## Traceability
<!-- Every Must requirement → design element → task → test. Empty cells are gaps. -->
| Req | Design (03/04/05) | Test (07) | Task |
|---|---|---|---|
| R-01 | [..] | [AC-01 tests] | T-02 |
