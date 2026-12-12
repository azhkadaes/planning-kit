# 04 · Data model

> **AGENT INSTRUCTIONS**
> - **Read when:** Before touching entities, fields, enums, states, queries, migrations or API payloads.
> - **Must:** Use the exact entity, field and enum names here. Never invent a new enum value, state or field.
> - **Must:** Respect allowed state transitions and the I- invariants; enforce them where the table says.
> - **Must:** Never return a *Private only* field from a public surface.
> - **May edit:** Only for a task that explicitly covers a data change; update this file in the same change as the migration.

<!-- Model business reality, not screens. Relationships that carry information are entities themselves. -->

## Entities
| Entity | Purpose | Owner (system/role) | Key fields (type, constraint) |
|---|---|---|---|
| [Product] | [..] | [Admin] | `id` uuid · `slug` unique · `status` enum(…) |
| [AlternativeRelationship] | [Directional link with its own data] | [Admin] | `fromId`, `toId`, `reason`, … |

## Relationships
[Product 1 —< AlternativeRelationship >— 1 Product, etc.]

## Lifecycle states
| Entity | States | Allowed transitions | Who can trigger |
|---|---|---|---|
| [Booking] | draft → confirmed → cancelled | draft→confirmed, confirmed→cancelled | [Staff] |

## Invariants
| ID | Invariant | Enforced at | Test |
|---|---|---|---|
| I-01 | [..] | [DB constraint / transaction / service] | [..] |

## Public vs private fields
<!-- Define projections so private data can't leak by accident. -->
| Entity | Public projection | Private only |
|---|---|---|
| [Product] | name, slug, summary | internalNotes, affiliateUrl, verification |

## Enums and closed sets
<!-- Agents must use these exact values. -->
- `status`: [..]

## Data quality checks (if data-heavy)
Completeness · accuracy · timeliness · uniqueness · consistency · validity → [which checks, where they run, what happens on failure].

## Seed / fixtures
[Command, roles, starting records used by tests and demos.]
