---
name: review-spec
description: "Review submitted specs one at a time and publish independent human approvals through a pull request. Use when asked to review, check, approve or verify specs."
generated:
  by: "pi/gpt-6.2-sol"
  at: "2026-12-17T10:56:40+00:00"
verified: []
---

# Review and approve specs

Drafts under `spec-drafts/` on the remote default branch are pending review. A human who did not author the draft must explicitly approve the reviewed revision. An agent review tells that human what to fix or decide first; it never replaces their approval, even in a fresh session.

For pilot product work, check the feature issue and merged owner-approved vision using [run-harness](../run-harness/SKILL.md). Record the approval PR and governing revision in the issue once merged; do not mark the specification gate passed earlier.

## List pending drafts

Fetch the remote default branch and read the queue from that ref, not from local or unmerged drafts. If you cannot refresh the queue, report that rather than approving from a stale copy. For each `spec.md` under `spec-drafts/`, show its path, title, and whether it is new or amends the spec at the same path under `spec/`. If there are none, say so and stop.

Ask which draft to go through first. For the selected draft, identify its human authors and link the latest submission PR if available. If authorship is unclear, ask the team to confirm it before allowing approval; do not infer it from `generated.by`. Handle one draft at a time, and finish or skip it before starting the next.

## Review the draft

Whoever wrote or edited the draft in this session shares the writer's assumptions. In that case, delegate the review to a subagent (Claude Code: the Agent tool; Pi: the `sdlc-reviewer` via `subagent` with `agentScope: project`). Use a worktree at the reviewed default-branch revision so the reviewer can actually read the queued draft. Pass only the draft path and this skill's path, and tell it to follow [Check](#check) and [Report](#report) only. Do not pass your own conclusions or the conversation's reasoning.

### Check

Read the draft, the approved spec it amends (if any), its parent and child specs, the [write-spec rules](../write-spec/SKILL.md) and the [template](../write-spec/template.md). Read implementation code only if the draft claims to describe existing behaviour.

| Area | Question |
| --- | --- |
| Structure | Does it follow the template's headings and scenario syntax, with `generated` and `verified` front matter? |
| Context | Is the problem and the reasoning behind consequential choices stated, without invented motivations? |
| Blueprint | Are the rules general, unambiguous and free of contradictions with each other and with Context? |
| Scenarios | Does each have a starting condition, a trigger and an observable outcome? Do they cover the rules, including boundaries? |
| Gaps | Which open decisions would an implementer have to guess? Is each one named? |
| Scope | Does anything contradict the stated constraints, or exceed what the spec's purpose needs? |
| Content | Are there acceptance criteria, checklists, task lists or test instructions that do not belong in a spec? |
| Amendment | For an amendment, which promises of the approved spec does the draft change or drop? |

### Report

Scale the review to the draft's stated purpose, scope and time budget. A short proof of concept needs fewer rules written down than a production feature. Mark a finding blocking only when a reasonable implementer's guess could produce behaviour the draft's purpose rules out. A detail that any reasonable choice would satisfy is at most should fix: suggest a default, or suggest naming it as the implementer's decision. On a repeat review, check first whether the earlier findings were resolved, and raise new depth only when it would change the outcome.

Do not edit any file. Report findings, most severe first:

- **Blocking:** an implementer's guess could produce behaviour the draft's purpose rules out, or the draft contradicts itself.
- **Should fix:** unclear, incomplete or misplaced content that does not block implementation.
- **Note:** optional improvements.

For each finding, quote or point to the passage and say what change or decision would resolve it. End with the decisions only a human can make.

## Decide

Show the findings to the human and ask them to choose one:

- **Request changes:** leave the draft pending and give its author the findings and decisions to resolve. The author submits the revision using [write-spec](../write-spec/SKILL.md). Review the updated draft once it lands; approval does not carry over to a revised draft.
- **Approve:** only an independent human reviewer can approve. Recommend approval only when no blocking findings remain. If the reviewer chooses to approve over open findings, name them before they confirm and record them in the approval PR.
- **Skip:** leave the draft in `spec-drafts/` and move on.

## Approve

Get explicit approval in the human reviewer's own words for the exact revision reviewed. Confirm their `human:<id>` and that they did not author or substantively edit the draft. An agent review, a passing check, the draft submission merge, or silence is not approval. If there is no independent approver, leave the draft pending. Then:

1. Refresh the remote default branch. If the draft, its supporting files, or relevant approved specs changed since review, review the changes and obtain fresh approval before proceeding. Start a dedicated approval branch from the refreshed default branch, such as `spec/<path>`. If an approval PR is already open for this draft, report it rather than opening a duplicate.
2. Record the human check as one entry in `verified`: `by: "human:<GitHub-login>"` and `at: "<RFC 3339 timestamp>"` with an explicit UTC offset and no earlier than `generated.at`. Replace any earlier entry. Preserve all other bytes of the draft; approval does not rewrite it.
3. Use exactly `spec/<path>` as the branch name. Move the selected draft and its supporting files unchanged to the corresponding paths under `spec/`, replacing the approved spec for an amendment. Leave child drafts and unrelated files alone. Resolve broken links or support-file changes in a new draft submission before approval; the CI exemption only permits the move and verification entry. Run host checks and commit only these changes as `Approve spec: <title>`.
4. Inspect the PR diff, push the branch to the same repository, and open a pull request to the default branch titled `Approve spec: <title>`. Include the submission PR if known, the reviewed default-branch commit, the human spec author(s), the independent approver, the disposition of review findings, and the feature issue without closing it. Ask the independent approver to inspect the move and post the exact line `Approve spec: <full approval PR head SHA>` in their own GitHub comment. Have a maintainer re-run the approved-spec workflow after the comment so CI picks up the decision. Never post that comment on their behalf, push to the default branch, or merge the PR yourself. If publishing fails, report what remains local rather than claiming the approval was published.

Return the approval PR link. Until it merges, the draft is still pending and any previous approved spec remains in force. Only after merge does the new or amended spec govern implementation.
