# 02 · Requirements

> **AGENT INSTRUCTIONS**
> - **Read when:** Every task: read the R-, AC-, BR- and N- rows your task lists, plus the Glossary.
> - **Must:** Use only Glossary terms in code, UI copy, tests and docs. Never use a listed banned synonym.
> - **Must:** Treat each AC as a test specification: one AC → at least one named test (see `07-TEST_PLAN.md`).
> - **Must:** Never rewrite, renumber or delete an ID. Never edit an AC to match your implementation.
> - **May edit:** Only when the human asks, or when drafting new rows marked `Status: Proposed` for human approval.

<!-- One observable behavior per row. Stable IDs (R-01, AC-01) never get reused or renumbered.
Every Must has at least one acceptance scenario including a failure or boundary case. -->

## Glossary
<!-- Every domain noun used anywhere in the docs or code. One term per concept; list banned synonyms. -->
| Term | Meaning | Not to be confused with / don't call it |
|---|---|---|
| [Booking] | [..] | [reservation, order] |

## Functional requirements
| ID | Requirement · priority | Acceptance scenarios | Depends on |
|---|---|---|---|
| R-01 | [Actor/system] must [observable behavior]. **Must** | **AC-01** Given [state], when [action], then [visible outcome + persisted result]. **AC-02** (boundary/failure) Given …, when …, then … | [D-01 / none] |
| R-02 | … **Later** | … | … |

Alternative format if you prefer EARS: *WHEN [trigger] THE [system] SHALL [response].*

## Business rules (shared)
<!-- Rules used by more than one requirement live here once and are referenced by ID. -->
| ID | Rule | Enforced where (see 03/04) |
|---|---|---|
| BR-01 | [e.g. At most one confirmed booking per field per overlapping time range] | [Backend write, atomic] |

## Non-functional requirements
<!-- Always give a target AND the condition. "Fast" is not a requirement. -->
| ID | Quality | Target and condition | How verified |
|---|---|---|---|
| N-01 | Performance | [p95 < 300 ms for /search at 50 rps] | [Load test cmd] |
| N-02 | Accessibility | [Primary flow fully keyboard operable, WCAG 2.2 AA] | [axe + manual] |
| N-03 | Security / privacy | [Private fields never in public responses] | [Projection test] |
| N-04 | SEO / rendering | [Core content in server HTML] | [Fetch without JS] |

## Edge-case checklist
Tick the ones that matter and make sure each ticked case has an AC:
- [ ] Permission denied / wrong role
- [ ] Empty, missing or stale data
- [ ] Duplicate or simultaneous actions
- [ ] Retries, timeouts, partial writes
- [ ] Dates, time zones, currency, locale
- [ ] Very large input / limits
- [ ] What happens to existing records when this ships (migration)
