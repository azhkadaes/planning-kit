# 07 · Test plan

> **AGENT INSTRUCTIONS**
> - **Read when:** Every task, before writing code and before reporting done.
> - **Must:** Write the tests for your task's AC first, run them, show they fail, then implement.
> - **Must:** Follow §5 rules exactly. Never skip, delete, loosen or rewrite an existing test.
> - **Must:** Run the per-PR gate in §6 and report each command with its result.
> - **Must:** Update the *Status* column in §3 for every test you add.
> - **May edit:** §3 status column and new test rows for your task: yes. Strategy, gates and rules: only when the human asks.

<!-- Fill AFTER requirements/architecture and BEFORE the build plan, so every task is born with its tests.
For AI coding, tests are the agent's feedback loop: the agent can only be as correct as the checks it can run.
Rule of thumb: every acceptance scenario (AC-), business rule (BR-), invariant (I-), non-functional target (N-)
and architecture rule (A-) maps to at least one automated check, or is explicitly marked manual with a reason. -->

## 1. Strategy
| Level | Proves | Scope / examples | Tool | Command | Runs when |
|---|---|---|---|---|---|
| Static | Types, lint, formatting, no hard-coded tokens | Whole repo | [tsc, eslint, UI audit] | `[cmd]` | Every commit |
| Unit | Business rules and pure logic | Services, validators, BR-, I- | [vitest/pytest/…] | `[cmd]` | Every commit |
| Integration | Layers work with real infra | Repository + DB/emulator, projections, adapters (with fakes for third parties) | [..] | `[cmd]` | Every PR |
| Contract / API | Endpoints match the agreed shapes and errors | Request/response schemas, status codes, auth | [..] | `[cmd]` | Every PR |
| Architecture | Boundaries hold even when features pass | A- rules from 03 | [dependency-cruiser / ArchUnit / import-linter] | `[cmd]` | Every PR |
| End-to-end | Real user journeys through the UI | Core journey + top failure journeys from 01 | [Playwright/Cypress/…] | `[cmd]` | Every PR (smoke) / nightly (full) |
| Non-functional | N- targets | Performance, accessibility, security, SEO | [k6, axe, ZAP, Lighthouse] | `[cmd]` | Before release / nightly |
| Manual / exploratory | What automation can't judge | Visual polish, copy, odd paths | Checklist §8 | — | Before release |
| AI / LLM features only | Output quality stays above threshold | Eval set, grading rubric, regression set | [..] | `[cmd]` | Every prompt/model change |

Target mix: many unit, fewer integration, a handful of E2E covering journeys (not every edge case).

## 2. Test environments and data
| Item | Value |
|---|---|
| Local test DB / emulator | [How it starts; reset between tests] |
| Seed / fixtures | `[cmd]` · roles: [admin, user, anonymous] · records: [..] |
| External services | [Faked / sandbox / recorded]. Never call production from tests. |
| Time, randomness, IDs | [Frozen clock, seeded random, deterministic IDs] |
| Secrets for tests | [Test-only values in `.env.test`; names only here] |
| CI environment | [Provider, services started, parallelism] |

## 3. Requirement → test map (traceability)
<!-- One row per AC/BR/I/N/A. "Status" is updated by the agent in each task report. -->
| ID | Scenario (short) | Level | Test file / name | Status |
|---|---|---|---|---|
| AC-01 | [Overlap blocks 18:30 booking] | Unit + Integration | [`booking.service.test.ts › rejects overlap`] | [Planned / Written / Passing] |
| AC-02 | [Concurrent confirms → one wins] | Integration | [..] | |
| BR-01 | [..] | Unit | [..] | |
| I-01 | [..] | Integration | [..] | |
| N-01 | [p95 < 300 ms] | Performance | [..] | |
| A-01 | [Domain doesn't import DB] | Architecture | [..] | |
| Journey | [Search → Compare → Decide] | E2E | [..] | |

## 4. Edge and failure cases to test
<!-- Pulled from the 02 edge-case checklist; each ticked item gets a test. -->
- [ ] Permission denied / wrong role → [test]
- [ ] Empty / missing / stale data → [test]
- [ ] Duplicate or concurrent actions → [test]
- [ ] Timeouts, retries, partial writes → [test]
- [ ] Time zones / dates / locale → [test]
- [ ] Limits and large input → [test]
- [ ] Migration of existing records → [test]

## 5. Rules for the AI agent when testing
1. **Test first from the AC.** For each AC in the task, write the failing test, show it failing, then implement.
2. Test behavior through public interfaces, not private internals.
3. Never delete, skip, loosen or rewrite an existing test or assertion to make code pass. If a test seems wrong, stop and say why.
4. Don't mock the unit under test. Mock only external boundaries listed in §2.
5. Don't update snapshots or golden files without explaining the visible change.
6. Every bug fix starts with a test that reproduces the bug.
7. Report each AC as verified (test name + result) or not verified (reason). "Tests pass" alone is not evidence.

## 6. Quality gates
| Gate | Must pass |
|---|---|
| Per task / PR | Static + unit + integration + contract + architecture + E2E smoke; every AC in the task mapped and passing; no new skipped tests |
| Per phase (B00X exit) | Full E2E for journeys in that phase; traceability table has no empty rows for that phase |
| Release | Everything above + N- tests + manual checklist + `09-RELEASE_AND_OPS.md` readiness score |
| After deploy | Production smoke test (§7) green |

Coverage target: [e.g. 80% lines on services/; no target on UI glue]. Coverage is a hint, the AC map is the real measure.

## 7. Smoke tests
- **Architecture smoke (T-01):** [input] goes through server → service → repository → validation → output; evidence: [test name].
- **Post-deploy smoke:** [3–5 checks against the deployed URL: home loads, core journey step works, auth works, health endpoint].

## 8. Manual / exploratory checklist (before release)
- [ ] Core journey on [desktop, mobile] in [browsers]
- [ ] Keyboard-only pass of the primary flow
- [ ] Error, empty and loading states look right
- [ ] Copy and labels match the glossary
- [ ] [..]

## 9. Flaky tests and regressions
- A flaky test is a bug: quarantine only with an owner and a ticket, fix within [N days].
- Every production bug gets a regression test linked in `06-DECISIONS.md` spec sync log or the bug ticket.
