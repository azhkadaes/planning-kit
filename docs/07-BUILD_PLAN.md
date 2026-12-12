# 07 · Build plan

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
| B001 | Foundation + architecture smoke test | Smoke path green in CI, arch tests in place |
| B002 | [Core data layer] | [..] |
| B003 | [First real user journey] | [..] |

## Tasks
| ✓ | Task | Deliverable | Covers | Depends on | Must not touch | Evidence |
|---|---|---|---|---|---|---|
| [ ] | T-01 | Thin end-to-end slice through every layer | A-01…, smoke test | none | [..] | [test name + output] |
| [ ] | T-02 | [..] | R-01, AC-01, AC-02 | T-01, D-01 | [..] | [..] |

## Test plan
| Level | What | Where | Command |
|---|---|---|---|
| Unit | Services, rules (BR-, I-) | [..] | [..] |
| Integration | Repository + DB, projections | [..] | [..] |
| Architecture | A- rules | [..] | [..] |
| E2E | Core journey + key failures | [..] | [..] |
| Manual | [Checklist items not automatable] | — | — |

## Traceability
<!-- Every Must requirement → design element → task → test. Empty cells are gaps. -->
| Req | Design (03/04/05) | Task | Test |
|---|---|---|---|
| R-01 | [..] | T-02 | [..] |
