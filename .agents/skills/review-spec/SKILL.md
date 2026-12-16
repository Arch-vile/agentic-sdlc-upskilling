---
name: review-spec
description: "List the draft specs under spec-drafts/ that await approval, review them one at a time, and move each approved spec into spec/. Use when asked to review, check, approve or verify specs."
generated:
  by: "claude-code/claude-opus-5-5"
  at: "2026-12-16T12:34:22+00:00"
verified: []
---

# Review and approve specs

Drafts live under `spec-drafts/`, at the path they will have under `spec/`. A draft becomes an approved spec only when a human approves it. An agent review tells that human what to fix or decide first; it never replaces their approval.

## List pending drafts

Find every `spec.md` under `spec-drafts/`. For each, show its path, its title, and whether it is new or amends the spec at the same path under `spec/`. If there are none, say so and stop.

Ask which draft to go through first. Handle one draft at a time, and finish or skip it before starting the next.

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

- **Fix first:** resolve the findings and decisions with the human, amend the draft following write-spec, and commit it. Review it again when the changes are substantive.
- **Approve:** recommend this only when no blocking findings remain. The human may still approve over open findings; name them before they confirm.
- **Skip:** leave the draft in `spec-drafts/` and move on.

## Approve

Approval comes only from the human, in their own words, for this draft. An agent review, a passing check or silence is not approval. Ask for their identifier if you do not know it. Then:

1. Record their check in the draft's `verified` field as described in the [markdown-writer skill](../markdown-writer/SKILL.md): `by: human:<id>` and the current time. It must not be earlier than `generated.at`. For an amendment, the new check replaces the earlier one.
2. Move the draft and its supporting files from `spec-drafts/<path>/` to `spec/<path>/` with `git mv`. For an amendment, the draft replaces the approved spec (`git mv -f`). Fix relative links that the move breaks.
3. Commit only these files with the message `Approve spec: <title>`.
4. Publish the approval through a pull request, never by pushing to the default branch. If you are on the default branch, first create a branch named `spec/<path>` from the current commit. Before pushing, show the commits the pull request will contain; if any are not about this spec, ask how to separate them. Push the branch and open a pull request to the default branch titled `Approve spec: <title>`. Its description summarises what the spec covers and how the review findings were resolved.

The approved spec governs implementation once the pull request is merged. Then return to the list of pending drafts.
