# AI Coding Planning Kit

A reusable set of files to fill in **before** an AI agent writes code, plus the commands that keep every agent session consistent during development. Copy this folder into the project root and follow **`GUIDE.md`** step by step.

**Start here:** `GUIDE.md` (your playbook) · `PROMPTS.md` (standard commands) · `AGENTS.md` (what the agent obeys) · `scripts/check_docs.py` (finds gaps).

Built from: your earlier GPT template (kept: stable IDs, acceptance scenarios with boundary cases, blocking decisions, architecture smoke test, copyable task brief, execution baseline) plus the five sources listed at the end.

---

## 1. Best practices in one page

**Decide first, generate second.** AI makes code cheap, so it will happily build the wrong structure fast. Settle the decisions that must not be improvised (scope, data ownership, trust boundaries, routes, build order) before asking for code. *(Aning)*

**Write what you are NOT building.** Agents fill gaps with plausible features (reviews, accounts, dashboards). An explicit non-goals list blocks "reasonable but unwanted invention". *(Aning)*

**Every rule says why.** "Database: Postgres" is weak. "UI never queries the DB directly; data access goes through repositories so storage can change" is a constraint an agent can follow and a reviewer can check. *(Aning)*

**Unresolved means written as unresolved.** Never let the agent choose business logic because the prompt was silent. Open questions block only the tasks that depend on them. *(Aning, GPT template)*

**Give every responsibility one obvious home and one extension point.** Otherwise the agent builds `Parser2` beside `Parser`, or grows a god-file. Keep a "where does X go" map. *(Architect→CTO)*

**A few dependency rules, enforced by tests.** One page of rules with reasons (e.g. domain must not import infrastructure), then architecture tests that fail the build. Functional tests can pass while boundaries are broken: in one benchmark only 13% of passing patches were architecturally correct. *(Architect→CTO)*

**Small, navigable, current context beats big context.** A tiny root rules file (AGENTS.md / CLAUDE.md) that points to deeper docs; load per-feature docs only when needed. Skip history and aspirations. Add rules learned from real agent failures; generic boilerplate adds cost without helping. *(Architect→CTO)*

**Closed sets, not plausible values.** Give the agent a token list, enum list, route list, and glossary so it picks from named options instead of inventing. Audit for hard-coded values. *(Friedman/Pandya)*

**Decisions are infrastructure.** Every decision goes into a spec file the agent reads; when the system changes, a sync step flags which specs are stale. *(Friedman/Pandya)*

**Prove the architecture with a thin vertical slice.** The first task is a smoke test through every layer (UI → service → repository → validation → DB), not a feature. *(Aning, GPT template)*

**Build in bounded phases with evidence.** Each task names the requirement IDs it covers, what it must not touch, the exact commands to verify, and the evidence to report. *(Aning, PangeranSilaen, GPT template)*

**Traceability across files.** Every requirement appears in design and in a task; terms are identical across files; update all affected files together when scope changes. *(PangeranSilaen)*

**Tests are the agent's feedback loop, planned before tasks.** Every acceptance scenario, rule and boundary maps to a named test; agents write the failing test first and may never weaken one. *(GPT template, Architect→CTO, PangeranSilaen)*

**Production readiness is a separate, later gate.** Reliability, security, observability, data quality, cost and ownership are checked before launch, not at kickoff. *(Bathula, Aning)*

---

## 2. The file set and why each one reduces AI mistakes

| # | File | Fill when | Mistake it prevents |
|---|---|---|---|
| 0 | `AGENTS.md` (copy as `CLAUDE.md` too if you use Claude Code) | First, kept short | Agent ignores conventions, runs wrong commands, reads the wrong docs, repeats past failures |
| 1 | `docs/01-PRODUCT.md` | Before any tech choice | Scope creep, invented features, building for the wrong user |
| 2 | `docs/02-REQUIREMENTS.md` | After product | Vague "done", missed edge cases, untestable asks, synonyms drifting |
| 3 | `docs/03-ARCHITECTURE.md` | After requirements | Accidental structure, duplicate abstractions, UI-as-security, leaky layers |
| 4 | `docs/04-DATA_MODEL.md` | With architecture | Fields added to the wrong entity, broken invariants, private data leaking to public views |
| 5 | `docs/05-UI_SPEC.md` *(UI projects only)* | Before UI tasks | Invented colors/spacing, wrong component, missing loading/empty/error states |
| 6 | `docs/06-DECISIONS.md` | Continuously | Agent silently deciding business rules; future agents reversing settled choices |
| 7 | `docs/07-TEST_PLAN.md` | Before the build plan | Agent "done" without proof; tests that test nothing; weakened tests; untested edge cases and boundaries |
| 8 | `docs/08-BUILD_PLAN.md` | Last before coding | "Build the whole app" prompts, wrong order, no way to verify |
| 9 | `docs/tasks/TASK-TEMPLATE.md` | Per task | Under-specified prompts, unreported unverified cases |
| 10 | `docs/09-RELEASE_AND_OPS.md` | Review rules before coding; rest before launch | Unreviewed drift, broken deploys with no rollback, docs going stale after changes |

**Agent tooling (also in the kit):**

| File | Purpose |
|---|---|
| `GUIDE.md` | Your step-by-step playbook: setup, plan, build loop, change, release |
| `PROMPTS.md` + `claude-commands/*.md` (move into `.claude/commands/`) | 13 standard commands (`/plan-doc`, `/start-task`, `/review-task`, `/change`, …) so every session runs the same way |
| `CLAUDE.md` | One line, `@AGENTS.md`, so Claude Code loads the same rules |
| `scripts/check_docs.py` | Lists unfilled placeholders, IDs referenced but never defined, and requirements without tests or tasks |

Every doc opens with an **AGENT INSTRUCTIONS** block (when to read it, what the agent must do, what it may edit), and `AGENTS.md` holds the session protocol, stop-and-ask conditions, exact commands and a fixed report format.

Keep each file current-state only. If a file grows past ~2 pages, split it by feature (`docs/features/<name>.md`) and link it from the parent.

## End-to-end coverage

| Stage | What happens | File |
|---|---|---|
| 1. Discover | Problem, users, outcome, non-goals | 01 |
| 2. Specify | Requirements, AC, rules, NFRs, glossary | 02 |
| 3. Design | Architecture, boundaries, data, UI | 03, 04, 05 |
| 4. Decide | Open questions and decisions, kept current | 06 |
| 5. Plan tests | Strategy, envs, data, AC → test map, gates | 07 |
| 6. Plan build | Phases, tasks, baseline commands | 08 |
| 7. Execute | One task brief at a time, test-first | tasks/, AGENTS.md |
| 8. Review and merge | Spec + structure + CI review | 09 §1 |
| 9. Release | Release checklist, rollback, readiness score | 09 §3–4 |
| 10. Operate | Monitoring, incidents, lessons back into AGENTS.md | 09 §5 |
| 11. Change | Scope changes flow through every affected file | 09 §6, 06 |

---

## 3. How to use

Follow `GUIDE.md`. In short: fill 01 → 08 with `/plan-doc`, derive tests and tasks with `/plan-tests` and `/plan-tasks`, run `/audit-docs` and `/ready-check`, then loop `/brief` → `/start-task` → `/review-task` per task. Scope changes go through `/change`.

---

## 4. Ready-to-code gate

- [ ] Product: user, problem, outcome and success measure are written; non-goals list exists.
- [ ] Every Must requirement has an ID and at least one testable acceptance scenario, including one failure or boundary case.
- [ ] Glossary covers every domain noun used in requirements.
- [ ] Stack choices each have a reason tied to a requirement.
- [ ] Architecture names layers, trust boundaries, dependency rules (with reasons) and a "where does X go" map.
- [ ] Data model lists entities, owner, lifecycle states and where each invariant is enforced.
- [ ] No open decision blocks T-01.
- [ ] Test plan has levels, tools, commands, test data and environments filled in; external services are faked or sandboxed.
- [ ] Every Must AC, business rule, invariant, NFR and architecture rule has a planned test in the 07 map (or is marked manual with a reason).
- [ ] Per-PR, phase and release gates are defined.
- [ ] Build plan has T-00 (test harness + CI) and T-01 (thin end-to-end slice), plus real setup, test, lint and build commands.
- [ ] Review rules (09 §1) and rollback approach are written.
- [ ] `AGENTS.md` is under ~150 lines, points to every doc above, and its Commands and Off-limits are filled.
- [ ] `python scripts/check_docs.py` reports CLEAN (or only items you accepted).
- [ ] Traceability: each Must requirement appears in design, in a test and in a task.

---

## Sources

- Emmanuel Aning, *Architecture First, Code Later* — https://www.aningdesign.com/blog/software-architecture-before-coding-ai-apps
- Vitaly Friedman (summarizing Hardik Pandya), *How To Make Your Design System AI-Ready* — https://www.linkedin.com/feed/update/activity:7453353661184811009 and https://smashingmagazine.com/2026/06/how-make-design-system-ai-ready/
- Baharath Bathula, *Designing Production Data & AI Systems* (production readiness scorecard, data quality checklist) — https://github.com/BaharathBathula/designing-production-data-ai-systems
- Pangeran Silaen, *template-prd* (design / requirements / tasks split, EARS-style criteria, `_Requirements:_` links) — https://github.com/PangeranSilaen/template-prd
- *Designing Architectures That Play Well With AI Agents* — https://architecttocto.substack.com/p/designing-architectures-that-play
