---
name: run-harness
description: "Start or resume product work in this workshop repository, including intake, spec, design, implementation, fixes and acceptance. Verify handoff evidence before proceeding."
generated:
  by: "claude-code/claude-opus-5-5"
  at: "2026-12-17T11:52:56+00:00"
---

# Run the workshop harness

Read [the operating guide](../../../docs/harness.md). This policy applies to pilot product work, not maintenance of the harness itself. Route by the next missing gate, not by what the user calls the task. Do not start feature work before an approved vision. Use the template to create or locate one GitHub issue per small feature. Confirm the human spec author and their GitHub login; an agent, bot, or shared automation identity cannot own a human decision.

1. No merged owner-approved vision: use [write-vision](../write-vision/SKILL.md).
2. No independently approved, merged spec: use [write-spec](../write-spec/SKILL.md), then [review-spec](../review-spec/SKILL.md). No planning from a draft.
3. Approved spec, no authorized design for this work: use [plan-feature](../plan-feature/SKILL.md).
4. Design authorized: use [deliver-feature](../deliver-feature/SKILL.md). Use it again when preparing acceptance or handling feedback.
5. Defect in merged work: use [file-bug](../file-bug/SKILL.md), then route the issue through the appropriate gates.

## Evidence and stop rule

Refresh the remote default branch and read the actual issue, approval discussions, and immutable artifact links. Do not substitute checked boxes, labels, a branch name, a template filled by an agent, stale local files, or a request to "just implement" for evidence. For each pass, add an issue comment with gate, evidence link and exact revision, and human decision-maker/date where required. Keep the issue body's **Stage**, **State**, and **Next action / owner** current. Record both with `python3 -B scripts/sdlc_gate.py` (see `--help`). The script only records what you have verified; it does not decide whether a gate passed. If a gate is missing, failed, stale, or cannot be verified, set State to `Blocked` and report what is missing and who acts next. If GitHub is inaccessible or the issue does not exist yet, report the block in chat and leave a proposed update (`--dry-run`) rather than claiming it was published.

Never impersonate a human, post an approval on their behalf (even if their login is available), or merge a pilot PR. Recheck affected gates whenever approved behavior, authorized design, or the tested PR revision changes.
