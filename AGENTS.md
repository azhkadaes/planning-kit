# AGENTS.md

<!-- HUMAN NOTE: The root file every agent reads first. Keep it under ~150 lines: a map plus rules, not a manual.
Claude Code reads CLAUDE.md: create CLAUDE.md containing the single line `@AGENTS.md`, or copy this file.
Cursor: add `.cursor/rules/project.mdc` pointing here. Codex and most other tools read AGENTS.md directly.
Replace every [..] placeholder. `python scripts/check_docs.py` lists any you missed. -->

## What this project is
[One or two sentences: product, primary user.] **Current phase:** [B00X]. **Current task:** see `docs/08-BUILD_PLAN.md`.

## Session protocol (follow every session, in order)

**1. Start**
1. Read this file completely.
2. Read your task brief (`docs/tasks/T-XX.md`) and its row in `docs/08-BUILD_PLAN.md`.
3. Read ONLY the doc sections listed under "Read first" in the brief, plus any file the table below requires for the kind of change you will make.
4. Reply with a short **plan** before editing anything: the task in one sentence, files you will change, tests you will write (by AC ID), and any conflict or open question you found. Wait for approval when the brief says `Approval: plan first`.

**2. Work**
5. Write the failing tests for each AC in the brief. Run them and show they fail.
6. Implement the smallest change that makes them pass, following `docs/03-ARCHITECTURE.md`.
7. Run every check in **Commands** below. Fix failures caused by your change. Report pre-existing failures; do not fix them unless the brief says so.

**3. Finish**
8. Update docs your change affects (status in `07-TEST_PLAN.md §3`; data model, architecture or UI spec if structure changed; add a spec-sync row in `06-DECISIONS.md`).
9. Reply with the **report** using the exact format at the bottom of this file. Then stop. Do not start another task.

## Stop and ask (do not guess) when
- a requirement, AC or business rule you need is missing, ambiguous or contradicts another doc
- your task is blocked by an open Q- in `docs/06-DECISIONS.md`
- the change would break an A- rule, add a dependency, enum, token, route, entity or field not already in the docs
- a test you did not write fails and seems wrong
- a command in **Commands** fails for an environment reason
- you would need to touch a path under **Off-limits**
When you stop, write the question as a proposed Q- row (question, options, consequences, what it blocks).

## Which doc to read
| Before you… | Read |
|---|---|
| start any task | `docs/08-BUILD_PLAN.md` (your row) + your brief |
| write or change tests | `docs/07-TEST_PLAN.md` |
| change behavior or scope | `docs/01-PRODUCT.md`, `docs/02-REQUIREMENTS.md` |
| create a file, module, route or cross-folder import | `docs/03-ARCHITECTURE.md` |
| touch entities, fields, enums, states, queries, migrations | `docs/04-DATA_MODEL.md` |
| touch UI | `docs/05-UI_SPEC.md` |
| rely on a rule that may be undecided | `docs/06-DECISIONS.md` |
| review, release, deploy or apply a scope change | `docs/09-RELEASE_AND_OPS.md` |
| work on feature [name] | `docs/features/[name].md` |

Each doc starts with an **AGENT INSTRUCTIONS** block. Obey it.

## Commands (use exactly these; never substitute)
| Purpose | Command |
|---|---|
| Install | `[cmd]` |
| Run dev | `[cmd]` |
| Seed test data | `[cmd]` |
| Unit + integration tests | `[cmd]` |
| Single test file | `[cmd] <path>` |
| E2E smoke / full | `[cmd]` / `[cmd]` |
| Lint + typecheck | `[cmd]` |
| Architecture tests | `[cmd]` |
| Build | `[cmd]` |
| Docs check | `python scripts/check_docs.py` |
**Done = all of these pass:** [list the gate commands from `07-TEST_PLAN.md §6`].

## Rules
1. One task at a time. Never start the next task, and never build anything in the non-goals list.
2. Never invent business rules, fields, enums, states, routes, tokens or dependencies. Use names from the glossary, data model and UI spec exactly.
3. Put code where the "Where does X go?" map in `03-ARCHITECTURE.md` says. Extend existing modules; never create parallel versions.
4. Test first. Never skip, delete, loosen or rewrite a test, and never edit an AC to make work pass.
5. Never commit secrets. Never call production services from tests or local runs.
6. Never deploy, run migrations on shared environments, or push to [main branch] without the human's explicit go-ahead.
7. Never rewrite or renumber IDs (R-, AC-, BR-, N-, A-, I-, D-, Q-, T-).

## Off-limits
- [paths / files / configs the agent must never change, e.g. applied migrations, auth config, CI secrets]

## Conventions
| Topic | Rule |
|---|---|
| Language / versions | [..] |
| Folder layout | By [feature / layer]; map in `03-ARCHITECTURE.md` |
| Naming | [files, components, functions, tables] |
| Errors / logging | [pattern] |
| Branch / commit | Branch `t-XX-short-name`; commit message starts with `T-XX:` |

## ID and status vocabulary (same everywhere)
| Prefix | Meaning | Lives in |
|---|---|---|
| R- / AC- / BR- / N- | Requirement / acceptance scenario / business rule / non-functional | 02 |
| A- | Architecture rule | 03 |
| I- | Data invariant | 04 |
| Q- / D- | Open question / decision | 06 |
| B- / T- | Phase / task | 08 |
Statuses: requirements `Proposed → Approved`; tests `Planned → Written → Passing`; tasks `Todo → In progress → In review → Done`; questions `Open → Decided`.

## Report format (end every task with exactly this)
```
TASK: T-XX — [title]
STATUS: Done | Blocked | Partial
CHANGED: [files]
TESTS ADDED: [test names → AC IDs]
CHECKS: [command → pass/fail] (one per line)
AC: AC-01 ✅ [evidence] · AC-02 ⚠️ [why not verified]
DOCS UPDATED: [files or "none"]
QUESTIONS / RISKS: [proposed Q- rows or "none"]
```

## Lessons from agent mistakes
<!-- HUMAN: add one line each time an agent gets something wrong. Remove a line once an automated check enforces it. -->
- [date] [what went wrong] → [rule]
