# 08 · Production readiness (before launch, not at kickoff)

<!-- "A prototype proves an idea; a production system delivers value repeatedly under pressure."
Score each 0–2 (0 missing, 1 partial, 2 done with evidence). Anything at 0 is a launch blocker unless accepted in 06-DECISIONS. -->

| Area | Check | Score | Evidence |
|---|---|---|---|
| Reliability | Failure modes listed; retries/timeouts; backups and restore tested; rollback plan | | |
| Scalability / performance | N- targets met under expected load | | |
| Security | Authz on server for every mutation; secrets out of client; input validated; dependency scan | | |
| Observability | Logs, metrics, alerts on core journey; error tracking | | |
| Data quality | Completeness, accuracy, timeliness, uniqueness, consistency, validity checks in place | | |
| Governance / compliance | Data ownership, retention, privacy, audit trail | | |
| Cost | Expected monthly cost; limits/alerts on runaway usage | | |
| Ownership | Who is on call; runbook for top 3 incidents | | |

**AI/ML features only:** model/prompt versioning, evaluation set and threshold, drift monitoring, fallback when the model fails.
