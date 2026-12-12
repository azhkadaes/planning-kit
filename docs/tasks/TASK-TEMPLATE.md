# Task T-XX · [One observable deliverable]

<!-- HUMAN: create with `/brief T-XX` (or copy this file to docs/tasks/T-XX.md), review it, then run `/start-task T-XX`.
One task = one reviewable change. "Approval: plan first" makes the agent stop after its plan until you say go. -->

> **AGENT INSTRUCTIONS**
> - **Read when:** At the start of the task, before anything else except `AGENTS.md`.
> - **Must:** Do exactly what this brief says: nothing outside Scope, nothing under Must not touch.
> - **Must:** If Approval is `plan first`, post your plan and wait for the human's go.
> - **Must:** End with the Report format from `AGENTS.md`, and fill *Report back* below.
> - **May edit:** *Report back* and *Status* only.

**Phase:** [B00X] · **Approval:** [plan first / go] · **Status:** [Todo / In progress / In review / Done]
**Covers:** [R-, AC-, BR-, N-] · **Depends on:** [T-, D-] · **Blocked by open questions:** [none / Q-]

**Read first:** `AGENTS.md`, [exact doc sections], [exact files / symbols], [current behavior if changing existing code]

**Scope**
- Do: [entry points, behavior to add]
- Preserve: [existing behavior that must not change]
- Must not touch: [files, modules, configs]
- Out of scope: [tempting adjacent work]

**Expected outcomes**
- Normal: [..]
- Boundary / failure: [..]

**Tests to write first** (from `07-TEST_PLAN.md §3`)
| AC / rule | Level | Test name |
|---|---|---|
| AC-XX | [unit/integration/E2E] | [..] |

**Verify**
- Commands: `[..]`
- Manual: [what to observe in UI / API / stored records]

**Definition of done**
- [ ] Tests for every listed AC written first, seen failing, now passing
- [ ] Every listed AC verified with evidence
- [ ] No existing test skipped, deleted or loosened
- [ ] All checks pass (test, lint, typecheck, arch, build)
- [ ] No new dependency, enum, token, route or module outside the plan without asking
- [ ] Docs updated if behavior or structure changed

---

## Before handing off (you)
- [ ] Desired behavior and affected entry points are clear
- [ ] No open question blocks this task
- [ ] The agent can run the checks with available env and data
- [ ] Requirement IDs, dependencies and evidence are listed

## Handoff
Run `/start-task T-XX` (Claude Code) or paste the `/start-task` prompt from `PROMPTS.md`.

## Report back (agent fills)
- Changed: [..]
- Checks: [..]
- Tests added: [..]
- AC status: AC-01 ✅ [evidence] · AC-02 ⚠️ [why not verified]
- New questions / risks: [..]
