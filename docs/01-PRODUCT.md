# 01 · Product

> **AGENT INSTRUCTIONS**
> - **Read when:** Any task that adds or changes user-facing behavior; any doubt about whether something is in scope.
> - **Must:** Treat **Non-goals** as forbidden: never build them, never add hooks "for later" unless listed under *Deferred, with door left open*.
> - **Must:** If a task seems to need something not in **MVP scope (in)**, stop and add a Q- row to `06-DECISIONS.md`.
> - **May edit:** Only when the human asks. Never change scope on your own.

<!-- Fill BEFORE choosing any technology. Architecture begins with product truth. -->

**Project / release:** [Name] · **Owner:** [Person] · **Status:** [Draft / Ready] · **Last updated:** [date]
**Existing system?** [New build / Change to existing app: link repo + describe current behavior first]

## Problem and user
| Topic | Fill in |
|---|---|
| Primary user | [Who, in one line] |
| Problem today | [What they struggle with and how they cope now] |
| Core question the product answers | [e.g. "What should I use instead?"] |
| Target outcome | [What the user can do after this release that they can't now] |
| Success measure | [Metric, baseline if known, target, how you'll observe it] |
| Constraints | [Deadline, budget, devices, existing systems, legal/data limits] |

## Core journey
[Actor + precondition] → [Step] → [Step] → [Visible outcome + what records change]

Example shape: Search → Understand → Compare → Decide.

## Alternate and failure journeys
| Situation | What the user sees | What they can do next |
|---|---|---|
| [Not found / no permission / service down] | [..] | [..] |

## Surfaces and actors
<!-- Surfaces may share data but must NOT share trust assumptions. -->
| Surface | Actor(s) | Purpose | In this release? |
|---|---|---|---|
| Public | [Visitor] | [..] | Yes |
| Admin | [Staff] | [..] | Yes |
| [Vendor portal] | [..] | [..] | Later |

## MVP scope (in)
- [Capability] → covered by R-[..]

## Non-goals (explicitly out)
<!-- The most valuable list for an AI agent. Name the plausible features it would otherwise add. -->
- [e.g. user accounts / reviews / AI recommendations / mobile app / public API / billing]

## Deferred, with door left open
<!-- Future capabilities you won't build now, and the cheap choice today that avoids lock-in. -->
| Later capability | Cheap step now | Not doing now |
|---|---|---|
| [Dedicated search engine] | [Search behind a service interface] | [No search infra] |
