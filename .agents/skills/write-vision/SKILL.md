---
name: write-vision
description: "Start a pilot project or revise its direction: draft the product vision and hand a dedicated PR to the project owner for approval."
generated:
  by: "pi/gpt-6.2-sol"
  at: "2026-12-17T10:56:40+00:00"
---

# Write the product vision

Read [the operating guide](../../../docs/harness.md) and [markdown-writer](../markdown-writer/SKILL.md). Confirm the project owner's GitHub identity; never infer ownership from a Git author. If `docs/vision.md` already has an owner-approved revision merged to the default branch and the text has not changed, reuse it.

Turn rough intent into one page in `docs/vision.md`: who uses it, their problem, a concrete sign of success, and what is out of scope. Use reasonable assumptions for reversible choices; ask the owner about decisions that change the product goal or scope. Do not write feature tasks or implementation. Open a dedicated vision PR targeting the default branch from a branch such as `vision/<project>`, with no implementation changes. If you cannot publish, give the owner the draft and the remaining steps.

Ask the owner to record explicit approval with the exact PR head SHA in a GitHub comment or review from their own account, then have a human merge. To verify later, check the approval and merge, and confirm the current default-branch vision content is identical to the approved revision. Link that evidence in each pilot issue. Until then, the next action belongs to the project owner or human merger, not an implementing agent.
