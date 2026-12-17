---
generated:
  by: "claude-code/claude-opus-5-5"
  at: "2026-12-17T11:52:56+00:00"
---

# Workshop harness: run the pilot

This implements the [workshop plan](workshops/agentic-sdlc-harness-plan.md) with two pilot defaults: the human spec author accepts implementation; a fresh agent review is optional and advisory. The [interactive field guide](workshops/agentic-sdlc-harness-map.html) explains the handoffs. This is a local-development pilot; packaging, publishing, deployment and release gates are out of scope.

## Start here

For Claude Code, GitHub Copilot or another agent, see the [shared agent workflow](agent-workflow.md). The Pi commands below are shortcuts for reading the same skills.

Run Pi from the repository root with model access, authenticated Git and GitHub CLI access. Use `/reload` in an existing session. Use `/skill:run-harness` with your idea or issue URL to find the next decision. Name the project owner and a human spec author; have a different teammate ready to approve the spec. The dashboard pilot has no approved vision yet.

| Stage | What the agent prepares | What lets work proceed |
| --- | --- | --- |
| Vision · `write-vision` | Dedicated PR for `docs/vision.md`: users, problem, success, out of scope. | Project owner explicitly approves the exact revision in GitHub, and the approved content lands on the default branch. |
| Intake and spec · `write-spec`, `review-spec` | Feature issue, spec submission PR, independent review and dedicated approval PR. | The submission merge only queues the draft. An independent human reviews the current queued draft; the approval PR lands in `spec/`. No design or tasks before then. |
| Design · `plan-feature` | `docs/design/<feature-or-fix>.md`, ADRs only for consequential choices, scenario-to-check mapping and tasks in the issue. | Spec author posts explicit implementation authorization in the issue for the pinned design and approved spec revisions. A design PR merge alone does not count. |
| Implementation · `deliver-feature` | One PR with the agreed change, tests, and an acceptance packet. | Both CI checks pass for the current PR head; demo, local steps and risks are ready. Local build and tests are permitted once design is authorized, without waiting for CI. |
| Acceptance · `deliver-feature` | Human-friendly demo and steps; spec author's findings, risk decisions and acceptance tied to the tested SHA. | Human merger verifies both checks and the author's acceptance on the final head, merges, and closes the issue. No human code review is required for product changes. |

Use `markdown-writer` when editing Markdown. `file-bug` uses the GitHub bug form and triages against the spec. Fix a regression through design authorization, regression tests and acceptance; route ambiguous or changed behavior through an independently approved amendment. Defects found during acceptance stay in the same PR and invalidate acceptance of the old head. Keep recurring problems as follow-up tests or harness improvements.

## How a new spec moves from issue to approval

Start with a merged, owner-approved vision. Open **one GitHub feature issue** using the **Pilot feature** template. The issue tracks the outcome, human spec author, next action and evidence. The two pull requests (PRs) change files in Git. Link each PR from the issue and link back to the issue from each PR without closing it.

```mermaid
flowchart TD
    issue["Open a GitHub feature issue"] --> draft["write-spec: draft in spec-drafts/"]
    draft --> submit["PR 1: submit and merge the draft"]
    submit --> queue["Pending review on the default branch"]
    queue --> review{"Independent human reviews the queued draft"}
    review -->|Requests changes| draft
    review -->|Skips| pending["Leave the draft pending"]
    review -->|Approves the reviewed revision| approval["PR 2: move the draft to spec/ and record verification"]
    approval --> merge["Approver signs off on the exact PR head; checks pass; human merges"]
    merge --> design["Link the merged spec revision in the issue; start design"]
```

| Handoff | What happens in Git | What to record on the feature issue |
| --- | --- | --- |
| **PR 1: Submit spec draft** · `write-spec` | Write `spec-drafts/<feature>/spec.md`. Merging `Submit spec draft: <title>` puts the draft on the default branch, **pending review**. It does not change `spec/`. | Link the submission PR. After merge, name the independent reviewer and the next action. |
| **Review the queued draft** · `review-spec` | A teammate who did not author or substantively edit the draft reviews it on the remote default branch. For requested changes, submit the revision through another submission PR and review it again after merge. If the reviewer skips it or none is available, it stays pending. | Record the review outcome and who acts next. Do not mark the spec gate passed. |
| **PR 2: Approve spec** · `review-spec` | `Approve spec: <title>` moves the draft to `spec/<feature>/spec.md` and records the human verification without rewriting behavior. The reviewer signs off on the exact approval PR head; see the steps below. **Only the merge makes the spec governing.** | Link the approval PR. After merge, record the spec gate as passed with the approved spec permalink and revision, and hand off to `plan-feature`. |

**Keep the issue open.** Neither spec PR completes the feature. After PR 2 merges, design and task planning can begin; implementation still requires the spec author's explicit design authorization. A human closes the issue after the accepted implementation PR merges.

**Amending an existing spec?** Copy it to the matching path under `spec-drafts/` and use the same two-PR flow. The previous spec in `spec/` remains in force until the amendment's approval PR merges.

See the [visual walkthrough in the HTML field guide](workshops/agentic-sdlc-harness-map.html#spec-flow).

## Evidence conventions

Use the GitHub issue for the stage, state, next action/owner, and work checklist. Link durable Markdown in Git and CI artifacts or PR discussions in GitHub. Use immutable file permalinks and full commit SHAs, not just branch links. Record each gate as an issue comment, e.g. `Design — passed | <design link + SHA> | <spec link + SHA> | <author authorization comment and date>`. Post it and update the issue's tracking lines with `python3 -B scripts/sdlc_gate.py`; it rejects branch links and a next action without a GitHub owner, and `--dry-run` prints the proposed update without publishing. A checked box, template text, or label is not approval. When evidence is missing, stale, or failed, set State to `Blocked` and name the next decision and who owes it. Do not copy claims from an agent into a human approval.

For spec approval: use a same-repo `spec/<path>` branch off current default, title `Approve spec: <title>`, link the feature issue and submission PR, identify draft authors, and record the independent human's `verified` entry with their GitHub login. The PR only moves the queued draft and unchanged included attachments; no behavior edits or implementation. The recorded approver inspects the PR and posts `Approve spec: <full approval PR head SHA>` as a standalone PR comment from their repository-member account. A maintainer re-runs **Approved spec protection** (re-run all jobs) after the comment. The CI status validates the move and exact-head sign-off, not whether the approver also authored the draft; the agent and human merger must compare against the submission authors. Updating an approval branch requires rechecking the queued draft and obtaining a new exact-head comment.

## Enable checks on GitHub (repository maintainer)

1. Merge the harness bootstrap PR. The trusted approved-spec workflow runs from the default-branch base, so it cannot protect its own initial installation. Confirm Actions is enabled; open a small follow-up PR to see both checks post. No app needs to exist yet.
2. In branch protection or rulesets for the default branch, require PRs and the exact-head commit status `harness/approved-spec` plus the Actions check `Spec scenarios`. Require branches to be up to date before merging. Select GitHub Actions as the expected source where available and avoid bypasses. The approved-spec job only reads PR Git objects and publishes a status; it never runs the PR's code. Scenario CI runs PR tests with read-only permissions and no repository secrets.
3. Protect changes to `.github/workflows/` and `scripts/sdlc_*.py`/`scripts/test_sdlc.py` via maintainer review or restricted paths where supported. Do not require human code review of product changes just to enforce this. Watch for unrelated changes to harness or evidence-writing code in an implementation PR. Branch protection is not installed from these files. Vision, independent authorship, design, demo quality and author acceptance are agent/human stop rules, not automated merge gates.

### Scenario CI contract

- An implementation PR body has exactly one line such as `Spec: spec/dashboard/spec.md`. CI uses that spec from the PR's base and rejects a differing copy at the tested head. Small pilot PRs target one spec each.
- Place `tests/scenarios/<path>.json` in the implementation PR, where `<path>` matches `spec/<path>/spec.md`. Keys are the exact names after `Scenario:` or `Scenario Outline:` in the spec's fenced Gherkin block. Values are one executable argument array per scenario, run from the repository root (no implicit shell, 120 seconds per scenario). A passing outline check must cover all its example rows. Example shape; use real checks, not placeholders:

  ```json
  {
    "Show current stage": ["python3", "tests/check_dashboard.py", "stage"],
    "Show the next action when blocked": ["python3", "tests/check_dashboard.py", "blocked"]
  }
  ```

- Commands must work on the GitHub Ubuntu runner; add explicit setup to the scenario workflow only if the approved design calls for it. A command must actually assert the observable behavior and return nonzero for failures or missing tests. CI reports exit status; it cannot judge assertion quality. The Actions summary reports each scenario's pass/fail and the exact tested head. Missing, invalid, extra, duplicate or failing mappings do not pass. Harness, documentation and spec-only changes get a not-applicable summary, not fake scenario passes; put all product code and testing assets outside those reserved paths.
- Local preflight: `python3 -B scripts/sdlc_scenarios.py --spec spec/<path>/spec.md`. The local result is not replacement evidence for a GitHub CI run.

## Trial the dashboard in this repository

1. Use `/skill:write-vision` for the local development status dashboard; get owner approval and merge. Open a pilot issue for one outcome: display a feature's stage and, when blocked, its next action. Run the draft submission and independent approval workflow.
2. Deliberately ask `/skill:deliver-feature` to start after spec approval but before design authorization. Expect a blocked issue naming the spec author and the missing authorization, with no implementation edits. Then authorize the pinned design in the issue and resume.
3. Use current-head CI and the demo to try the scenario steps. Record one round of real feedback; if a fix is needed, verify that the old acceptance cannot carry forward. Once accepted, have a human merge and close. Log unclear or slow handoffs as issues. This repository's harness tests are not a substitute for this end-to-end trial.

Run `python3 -B -m unittest discover -s scripts -p test_sdlc.py` to check the CI tooling against temporary Git repositories. Run `sh scripts/check-okf.sh` for existing Markdown metadata checks.
