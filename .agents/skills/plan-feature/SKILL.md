---
name: plan-feature
description: "Plan a pilot feature or regression fix after spec approval: write a design, map scenarios to checks, break down tasks, and request design authorization."
generated:
  by: "pi/gpt-6.2-sol"
  at: "2026-12-17T10:56:40+00:00"
---

# Plan a feature

Read [the operating guide](../../../docs/harness.md), [run-harness](../run-harness/SKILL.md) and [markdown-writer](../markdown-writer/SKILL.md). Follow the issue links and verify the owner-approved, merged vision and the independent approval PR for the governing spec. Inspect the spec on the refreshed default branch; it must match the approved revision and its human verification must not predate generation. Record the pinned spec permalink and approval PR in the issue. If there is only a queued draft, stop before design or task breakdown. If the work needs a behavior change or clarification, route to `write-spec` instead.

1. Write `docs/design/<feature-or-fix>.md`: goal, approach, affected areas, scope boundaries, alternatives or trade-offs, open decisions, and the proposed local run/test strategy. Link the issue, vision, and approved spec revision. Add a linked `docs/adr/<decision>.md` only for consequential architectural decisions; state context, decision and consequences.
2. Map each exact named `Scenario:` or `Scenario Outline:` to an automated check of its observable outcome, plus demo and hands-on steps. Cover all examples of an outline in its check. For a regression, name the additional regression assertion. Do not prescribe a dependency or build tool as approved unless the human explicitly agrees.
3. Put build and test tasks with verifiable outcomes in the issue checklist. Split into separate linked issues only when each can be worked on and verified independently.
4. Commit/publish the design and any ADR on a design-only branch or PR so the author can inspect immutable commit permalinks. The design need not merge separately. Ask the spec author to review the mapping and tasks, resolve open choices, and comment in their own account: `I authorize implementation of <design permalink/SHA> for <spec permalink/SHA> on this issue.` Include ADR links pinned to that revision. Ask for explicit approval of any proposed dependency or build tool.

Set the issue to Design / Blocked while waiting. Record authorization only after inspecting the author's comment; a design document or a PR merge is not permission. Then hand off to `deliver-feature`.
