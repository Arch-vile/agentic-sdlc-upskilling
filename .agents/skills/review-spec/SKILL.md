---
name: review-spec
description: "Review submitted specs one at a time and publish independent human approvals through a pull request. Use when asked to review, check, approve or verify specs."
generated:
  by: "pi/gpt-6.2-sol"
  at: "2026-12-16T12:47:25+00:00"
verified: []
---

# Review and approve specs

Drafts under `spec-drafts/` on the remote default branch are pending review. A human who did not author the draft must explicitly approve the reviewed revision. An agent review tells that human what to fix or decide first; it never replaces their approval, even in a fresh session.

## List pending drafts

Fetch the remote default branch and read the queue from that ref, not from local or unmerged drafts. If you cannot refresh the queue, report that rather than approving from a stale copy. For each `spec.md` under `spec-drafts/`, show its path, title, and whether it is new or amends the spec at the same path under `spec/`. If there are none, say so and stop.

Ask which draft to go through first. For the selected draft, identify its human authors and link the latest submission PR if available. If authorship is unclear, ask the team to confirm it before allowing approval; do not infer it from `generated.by`. Handle one draft at a time, and finish or skip it before starting the next.

## Review the draft

Whoever wrote or edited the draft in this session shares the writer's assumptions. In that case, delegate the review to a subagent (Claude Code: the Agent tool; Pi: the `subagent` tool). Pass only the draft path and this skill's path, and tell it to follow [Check](#check) and [Report](#report) only. Do not pass your own conclusions or the conversation's reasoning.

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
2. Record the human check in `verified`: `by: human:<id>` and the time they confirmed, no earlier than `generated.at`. For an amendment, the new check replaces the earlier one. Preserve the draft's `generated` metadata; approval does not rewrite the spec.
3. Move the selected draft and its supporting files to the corresponding paths under `spec/`, replacing the approved spec for an amendment. Leave child drafts and unrelated files alone. Repair relative links broken by the move without altering the approved behaviour. Run host checks and commit only these changes as `Approve spec: <title>`.
4. Inspect the PR diff, push the branch, and open a pull request to the default branch titled `Approve spec: <title>`. Include the submission PR if known, the reviewed default-branch commit, the approver, and the disposition of review findings. Never push to the default branch or merge the PR yourself. If publishing fails, report what remains local rather than claiming the approval was published.

Return the approval PR link. Until it merges, the draft is still pending and any previous approved spec remains in force. Only after merge does the new or amended spec govern implementation.
