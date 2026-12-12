# 03 · Architecture

> **AGENT INSTRUCTIONS**
> - **Read when:** Before creating any file, module, route, dependency or import across folders.
> - **Must:** Put new code where **Where does X go?** says. Extend the listed existing module; never create a parallel version (e.g. `FooService2`).
> - **Must:** Obey every A- rule. If a task cannot be done without breaking one, stop and ask.
> - **Must:** Never add a route, framework, library or external service that is not listed here without a D- decision.
> - **May edit:** Only after a D- decision in `06-DECISIONS.md`. Keep it current-state; delete outdated text instead of appending history.

<!-- Goal: legibility, locality, verifiability. Simplest structure that fits the product stage.
Every decision states WHY, tied to a requirement. Keep this file current-state only. -->

## Shape
[One paragraph: e.g. one web app, one database, one auth system, one deploy target.]

```
[UI] → [service] → [repository] → [validation] → [DB]
                              ↘ [external service adapter]
```

## Stack (each with a reason)
| Concern | Choice | Why (requirement it serves) |
|---|---|---|
| Framework | [..] | [e.g. N-04 needs server-rendered HTML] |
| Data store | [..] | [..] |
| Auth | [..] | [..] |
| Hosting / CI | [..] | [..] |

## Layers and responsibilities
| Layer | Owns | May call | Must not |
|---|---|---|---|
| UI | [Rendering, interaction] | Services | Query the DB, hold business rules |
| Service | [Use cases, business rules] | Repositories, adapters | Know storage details |
| Repository | [Persistence, projections] | DB client | Contain business rules |

## Dependency rules (max ~1 page)
<!-- Few, intentional, enforceable. Each with reason and how it's enforced. -->
| ID | Rule | Why | Enforced by |
|---|---|---|---|
| A-01 | Domain/service code does not import infrastructure/DB clients | Storage can change | [arch test / lint rule] |
| A-02 | Feature A does not import Feature B internals, only its public index | Locality | [..] |
| A-03 | External providers only via adapters | Swap/mocks | [..] |

## Where does X go? (extension map)
<!-- One obvious home per responsibility. Agents must extend these, not create parallel versions. -->
| To add… | Put it in | Extend existing |
|---|---|---|
| A new page | [`app/(public)/…`] | [layout X] |
| A new business rule | [`services/<feature>`] | [..] |
| A new query | [`repositories/<entity>`] | [..] |
| Validation schema | [`schemas/`] | [..] |
| An external API call | [`adapters/<provider>`] | [..] |

## Routes / endpoints
<!-- Closed list. A route exists only if it has a reason. -->
| Path | Surface | Access | Rendering | Purpose |
|---|---|---|---|---|
| `/` | Public | Anyone | [Server/static] | [..] |

Rendering rule: [e.g. "crawlable content server-side; client JS only for interactions"].

## Trust boundaries
| Question | Answer |
|---|---|
| What can anonymous users read? | [Published records only, via public projection] |
| Who can mutate what? | [..] |
| Where are permissions checked? | [Server, in service layer. Never only in UI.] |
| What client input is re-validated? | [All, with schemas in `schemas/`] |
| Logged in ≠ admin: how is admin proven? | [..] |
| Secrets live in | [env vars named …; never in client bundle] |

## Integrity and recovery
[Where invariants are enforced (atomic write / DB constraint), what retries do, how multi-step failures roll back, migration plan.]

## Architecture smoke test (T-01)
Input: [..] · Path: [server → service → repository → validation → rendered output] · Evidence: [test name / output that proves each layer ran].
