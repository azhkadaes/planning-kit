# 05 · UI spec (delete if no UI)

> **AGENT INSTRUCTIONS**
> - **Read when:** Before any UI work.
> - **Must:** Use only tokens from the tokens file and components from the library. Never hard-code colors, spacing, radii or font sizes.
> - **Must:** Implement every required state (loading, empty, error, success, no permission) for each screen you touch.
> - **Must:** Run the drift check before reporting done.
> - **May edit:** Only when the human asks or a D- decision changes a rule.

<!-- Decisions are infrastructure: anything the agent must not guess goes here.
Text specs beat asking the agent to decode mock-ups. Extending existing components beats generating new ones. -->

## Sources of truth
- Component library: [path / package]
- Tokens file: [path] — the ONLY allowed colors, spacing, radii, type sizes.
- Mock-ups (reference only): [link]

## Principles and priorities
1. [e.g. Clarity over density]
2. [..]

## Components: when to use
| Need | Use | Don't use | Notes / example |
|---|---|---|---|
| Primary action | `<Button variant="primary">` | Custom styled `<a>` | One per view |

## Required states per screen
| Screen | Loading | Empty | Error | Success | No permission |
|---|---|---|---|---|---|
| [..] | [..] | [..] | [..] | [..] | [..] |

## Accessibility
[Labels, focus order, keyboard paths, contrast, error announcements for the primary flow.]

## Responsive
[Breakpoints and layout changes.]

## Do / Don't
- Do: [..]
- Don't: hard-code hex values, px spacing, or font sizes.

## Audit and sync
- Drift check: `[cmd that flags hard-coded values]` runs in CI.
- When a token or component changes: update this file and list affected screens in `06-DECISIONS.md`.
