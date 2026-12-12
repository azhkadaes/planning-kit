# 09 · Review, release and operations

> **AGENT INSTRUCTIONS**
> - **Read when:** When asked to review, release, deploy, handle an incident or apply a scope change.
> - **Must:** For a review, check every row of §1 and report pass/fail per row.
> - **Must:** Never deploy, run migrations against shared environments or change secrets without the human's explicit go-ahead.
> - **Must:** For a scope change, follow §6 in order and list every file you changed.
> - **May edit:** Only the readiness evidence and checklists you were asked to fill.

<!-- Covers everything after code is written: how a task is reviewed and merged, how a release ships,
production readiness, running it, and how changes flow back into the docs. -->

## 1. Review and merge (every task)
| Step | Who | Check |
|---|---|---|
| Agent self-check | Agent | Task "Definition of done" ticked; report back filled |
| CI | Automated | Per-PR gate in `07-TEST_PLAN.md §6` green |
| Spec review | You | Behavior matches the AC; nothing from non-goals added; no invented rules |
| Structure review | You / second agent | Code sits where the "Where does X go" map says; no parallel duplicates; no new deps/enums/tokens/routes without a D- entry |
| Docs | You | Specs updated if behavior or structure changed (spec sync log in 06) |
| Merge | You | Squash/merge rule: [..] · branch naming: [..] |

Tip: a fresh agent session reviewing the diff against the task brief catches more than the agent that wrote it.

## 2. Environments
| Env | URL | Data | Deploys from | Who can deploy |
|---|---|---|---|---|
| Local | — | Seed | — | — |
| Preview / staging | [..] | [Seed / anonymized] | [PR / main] | [..] |
| Production | [..] | Real | [tag / main] | [..] |

## 3. Release checklist
- [ ] Phase exit criteria met (`08-BUILD_PLAN.md`)
- [ ] Release gate in `07-TEST_PLAN.md §6` passed
- [ ] Migrations reviewed; backup taken; rollback steps written below
- [ ] Env vars / secrets set in target env (names: [..])
- [ ] Feature flags: [which, default state]
- [ ] Changelog / release notes: [..]
- [ ] Post-deploy smoke test run and green

**Rollback plan:** [exact steps, who decides, how long it takes, what happens to data written since deploy]

## 4. Production readiness score
<!-- Score 0–2 (0 missing, 1 partial, 2 done with evidence). Any 0 blocks launch unless accepted as a D- entry. -->
| Area | Check | Score | Evidence |
|---|---|---|---|
| Reliability | Failure modes listed; retries/timeouts; backups + tested restore; rollback | | |
| Scalability / performance | N- targets met under expected load | | |
| Security | Server-side authz on every mutation; secrets out of client; input validated; dependency scan | | |
| Observability | Logs, metrics, alerts on the core journey; error tracking | | |
| Data quality | Completeness, accuracy, timeliness, uniqueness, consistency, validity checks | | |
| Governance / compliance | Ownership, retention, privacy, audit trail | | |
| Cost | Expected monthly cost; limits/alerts on runaway usage | | |
| Ownership | Who responds; runbook for top 3 incidents | | |

**AI/ML features:** prompt/model versioning, eval threshold met, drift monitoring, fallback when the model fails.

## 5. Operate
| Item | Value |
|---|---|
| Monitoring dashboard | [..] |
| Alerts → who | [..] |
| Runbooks | [Incident: steps] |
| Incident review | After each incident: what happened, regression test added, rule added to `AGENTS.md` lessons |

## 6. Change process (scope changes mid-build)
1. Record the change as a Q- or D- in `06-DECISIONS.md`.
2. Update the affected files together: 01 / 02 (requirements + AC) → 03 / 04 / 05 → 07 (test map) → 08 (tasks).
3. Mark tasks that are now invalid; never let an agent build against the old spec.
4. Note the update in the spec sync log.
