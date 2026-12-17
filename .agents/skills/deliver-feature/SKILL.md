---
name: deliver-feature
description: "Verify pilot implementation gates, build and test authorized work, prepare or refresh the PR acceptance packet, and route human testing feedback."
generated:
  by: "pi/gpt-6.2-sol"
  at: "2026-12-17T10:56:40+00:00"
---

# Deliver a feature

Read [the operating guide](../../../docs/harness.md) and [run-harness](../run-harness/SKILL.md). Before any implementation edits or delegation, read the feature issue; verify the approved vision and spec on the refreshed default branch and the spec author's explicit authorization for the exact design and spec revisions. Read the pinned design, ADRs and tasks. Stop at the first missing or stale gate. Do not edit `spec/` or `spec-drafts/` in an implementation PR. A behavior gap or change goes through a separate spec amendment and affected gates must pass again. Ask before adding a dependency or build tool or going outside the authorized design.

## Build and hand off

- Work on one implementation PR per small feature or regression. Include the authorized design unchanged if it has not landed; build, run and test locally without waiting for CI. Update issue tasks with evidence as work finishes.
- Register one real check per named scenario in the [scenario manifest](../../../docs/harness.md#scenario-ci-contract). A regression adds an assertion that fails without the fix. Run the runner locally before publishing. Report local checks as local, never as CI evidence.
- Use the [PR template](../../../.github/pull_request_template.md), including the exact `Spec:` line. For the current commit head, link CI expected-scenario results and the approved-spec check; provide screenshots/video for every scenario, local setup/run commands and hands-on steps, and known risks/untested areas. No fake demo or missing-result pass. For risky or unclear work you may ask the read-only `sdlc-reviewer` (`agentScope: project`) to compare the pinned spec, design and PR files; its review is advisory, not a gate.
- Enter Acceptance only when both checks pass on the current head and the packet is ready. Ask the spec author to run the steps and comment on the PR from their own account with the tested SHA, scenario findings, a disposition for each risk (or none), and an explicit accept/reject decision. Record it in the issue. If the author is unavailable, wait; do not silently substitute someone else.
- If hands-on testing finds a defect, record the observation, fix it in the same PR within the authorized scope, and refresh the full packet, CI and human acceptance for the new head. If it finds a spec gap, stop for a separate amendment. Record recurring issues as follow-up tests or harness improvements.

A human checks acceptance and required checks on the final head, merges, and closes the issue. Never merge yourself or invent sign-off. There is no release or deployment step in this pilot.
