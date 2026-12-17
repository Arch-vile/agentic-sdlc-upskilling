---
generated:
  by: "pi/gpt-6.2-sol"
  at: "2026-12-17T10:47:41+00:00"
---

# Proposed harness: from idea to accepted change

**Status: workshop proposal, not approved for implementation.** This plan combines the [workshop brief](agentic-sdlc-harness.md), [Mikko’s workflow notes](agentic-sdlc-harness-brainstorm-mikko.md), and [Emmi’s acceptance-gate notes](brainstorm-acceptance-gate-emmi.md). The defaults below are meant to be tried on one feature and revised based on what happens, not treated as permanent policy.

**New to the project?** Open the [interactive harness field guide](agentic-sdlc-harness-map.html) to explore the stages, practice a handoff, and see what belongs in the acceptance packet. On GitHub, download the HTML file and open it in your browser. The guide itself works offline; links to repository documents work when opened from a checkout.

## What we’re building

A workflow that lets agents take a small feature from a rough idea to a working change. Humans decide what to build, approve the intended behavior and design, and try the result. They don’t have to write or read code. Agents draft the artifacts, plan and implement the work, and prepare evidence. CI, not the implementing agent, reports test results for PR acceptance. **The pilot is for local development.** Once authorized, agents can build, run, and test the app locally without waiting for CI. Packaging, publishing, deployment, and release gates are out of scope.

Use **GitHub Issues for status and work**, **Markdown for durable decisions**, and **PRs and CI runs for evidence**. Start with one feature issue and one implementation PR per small feature. Put tasks in an issue checklist unless they can be worked on and verified independently. Link the issue, approved spec and revision, design, tasks, and implementation PR so someone new can follow the work without asking the agent that did it.

## Workflow and gates

| Stage | What the agent produces | What permits the next stage |
| --- | --- | --- |
| **1. Vision** (once per project) | `docs/vision.md`: who the product is for, what problem it solves, what success looks like, and what is out of scope. | A project owner approves the exact revision in a PR. Until it lands, agents can refine the vision but don’t start feature work. On an existing project, reuse an approved vision. |
| **2. Intake and specification** | A feature issue with the proposed outcome, scope, and human spec author. `write-spec` turns it into a focused draft with observable scenarios. If it covers several independently useful outcomes, split it before review. | Use the existing flow: merge the submission PR into `spec-drafts/`; `review-spec` checks the draft for gaps and an independent human approves the reviewed revision; merge the approval PR into `spec/`. No task breakdown from a pending draft. |
| **3. Design and task planning** | A short Markdown design: approach, affected areas, how each scenario will be tested, and any trade-offs. Record consequential architectural decisions in linked ADRs; don’t write an ADR for routine choices. Break the work into concrete build and test tasks once the spec is approved. | Proposed pilot default: the spec author checks the design against the approved spec and explicitly authorizes implementation in the issue, linking the reviewed design revision. Evidence: every scenario has a planned check, open decisions are resolved, and each task has a clear outcome. This can be one short handoff, not another meeting. |
| **4. Implementation** | A PR with the change, tests, and an acceptance packet. The agent can execute the approved tasks without asking at each step. | Start only once the earlier gates and authorization are recorded. Pause for decisions outside the approved plan, including new dependencies or build tools. Move to acceptance only when the required CI checks pass and the packet is ready. |
| **5. Acceptance and merge** | The packet below, tied to the current PR head, plus a record of what the spec author found during hands-on testing. | The spec author accepts the tested revision and explicitly decides which remaining risks are tolerable. A human merges only after that decision and required checks pass, then closes the issue. No human code review or release step is required. |

**How agents enforce gates in the pilot:** Before starting a stage, read the feature issue and follow the evidence links; a label or checked box alone doesn’t count. Record each pass in the issue with the gate name, artifact link and revision, and the decision-maker and date where a human decision is required. If evidence is missing, stale, or failed, mark the issue blocked and say who needs to do what next. Changes to approved behavior go back through `write-spec` and independent approval before work resumes; recheck affected downstream gates. Skills can enforce these stop rules for participating agents. They aren’t a substitute for repository-level enforcement of merge checks.

## What the spec author sees in an implementation PR

| Evidence | Owner | Required content |
| --- | --- | --- |
| Scenario test results | CI | Link a run on the current PR head that reports pass/fail for each named spec scenario. Missing results are not passes; agent summaries are navigation, not proof. |
| Demo | Implementing agent | Screenshots or a short video showing each scenario. |
| Hands-on test | Spec author | The agent supplies local run instructions and scenario steps; the author records what they tried and found. |
| Remaining risks | Implementing agent, decided by spec author | List assumptions, untested areas, and limitations; the author records which risks block merge. |
| Approved specs unchanged | CI | Fail an implementation PR that touches `spec/`. Exempt only dedicated approval PRs through the existing `spec/<path>` approval workflow, with no implementation changes; a branch name alone is not approval. |

If hands-on testing finds a defect, fix it in the same PR, regenerate the evidence for the new head, and get fresh acceptance. If it exposes a spec gap, stop and submit a separate amendment; never patch `spec/` in the implementation PR. If a bug appears later, file a GitHub issue with expected and actual behavior, reproduction steps and local environment, supporting evidence, and links to the scenario and affected revision. Triage against the approved spec: a regression returns through the fix and acceptance flow with a regression test; new or ambiguous behavior goes through spec review first. Turn recurring testing problems into proposed tests or harness improvements.

## Skills and rollout

| Skill | Pilot treatment |
| --- | --- |
| `write-spec`, `review-spec`, `markdown-writer` | Reuse the existing skills. `review-spec` is the readiness check before task breakdown; no separate feature-check skill. |
| `write-vision` | New: turn rough intent into a one-page vision and hand it to the owner for approval. |
| `plan-feature` | New: verify the approved spec, draft the design and any ADRs, map scenarios to checks, and propose tasks and the authorization handoff. |
| `deliver-feature` | New: check gate evidence, implement authorized work, and assemble or refresh the PR packet. Keep the human acceptance decision separate. |
| `file-bug` | New: turn an observation into a reproducible issue and recommend spec clarification or a regression fix. Start with an issue template and promote it to a skill if repeated use warrants it. |

**Build first, after agreement:** reuse the spec workflow, add the thin vision, planning, and delivery skills, and make the two CI acceptance checks visible on PRs. Use issue and PR templates rather than a new workflow engine. Trial one dashboard feature: show a feature’s current stage and, if blocked, its next action. Run the entire flow, including one deliberately missing gate and one round of acceptance feedback. The pilot succeeds if agents stop at the missing gate, then deliver without step-by-step steering, and the spec author can accept or reject from the demo, CI and hands-on test without reading code. Log the handoffs that were unclear or took too long.

**Defer:** a full software-factory onboarding guide, automated transitions, and the release workflow. For the pilot, use the interactive field guide and this plan: start at the vision PR or feature issue and follow the links to the next decision.

**Decisions to confirm before building:** Can the spec author alone accept implementation, given that spec approval is independent? Pilot recommendation: **yes**, with CI and recorded hands-on evidence; don’t silently substitute another person if the author is unavailable. Should a fresh agent check the implementation against the spec before human acceptance? Pilot recommendation: **optional and advisory** for risky or unclear changes, not a blocking gate until we see whether it catches problems CI and the demo miss.
