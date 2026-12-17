---
generated:
  by: "pi/gpt-6.2-sol"
  at: "2026-12-17T11:05:16+00:00"
---

# Use the SDLC harness from any coding agent

[`.agents/skills/`](../.agents/skills/) is the source of truth for Pi, Claude Code, GitHub Copilot and other agents. A skill is a Markdown procedure: if your client does not discover it or provide a slash command, open its `SKILL.md` from the repository root and follow it. Follow relative links from the skill's directory. There is no separate Claude or Copilot version of the workflow.

## Start a session

Give the agent an idea or a GitHub issue URL. For example:

> Read `docs/agent-workflow.md` and `.agents/skills/run-harness/SKILL.md`. Resume issue #123. Inspect its evidence links, then do only the next permitted step. If blocked, tell me which evidence is missing and who acts next.

Use [the operating guide](harness.md) for the pilot's GitHub setup and evidence requirements. Pi discovers the skills as `/skill:<name>`; Claude Code loads [the project rule](../.claude/rules/workshop-harness.md); GitHub Copilot can load [the repository instructions](../.github/copilot-instructions.md). If automatic instructions are unavailable in your client or session, use the prompt above or attach the two files explicitly.

## Choose the next skill

| If the next step is… | Read and follow… |
| --- | --- |
| Find the current stage or recover a handoff | [`run-harness`](../.agents/skills/run-harness/SKILL.md) |
| Establish the product direction before feature work | [`write-vision`](../.agents/skills/write-vision/SKILL.md) |
| Draft or amend feature behavior | [`write-spec`](../.agents/skills/write-spec/SKILL.md) |
| Review a queued draft with an independent human | [`review-spec`](../.agents/skills/review-spec/SKILL.md) |
| Design against the merged spec and request authorization | [`plan-feature`](../.agents/skills/plan-feature/SKILL.md) |
| Implement authorized work, prepare acceptance, or respond to feedback | [`deliver-feature`](../.agents/skills/deliver-feature/SKILL.md) |
| Report and triage an observed defect | [`file-bug`](../.agents/skills/file-bug/SKILL.md) |
| Create or edit Markdown anywhere in the repository | [`markdown-writer`](../.agents/skills/markdown-writer/SKILL.md) |

## Translate tools, not gates

- **Read and inspect.** Use your client's file and terminal tools. Before advancing, refresh the remote default branch and inspect the actual issue, artifact revisions, human decisions and CI. A label, checked box, or agent summary is not evidence.
- **Publish and track.** Use authenticated `gh` or an equivalent GitHub integration to read or update issues and PRs. If you cannot inspect or publish required evidence, report the block and give the human the exact next action or draft comment. Don't invent a link or claim a state change.
- **Get a fresh review when required.** In Pi, use the `sdlc-reviewer`; in Claude Code or Copilot, use an isolated reviewer if available. For required draft review after writing or editing it in the same session, pass only the draft path and `review-spec`'s Check/Report instructions, and point the reviewer to the reviewed revision. If your client cannot isolate context, hand off to a fresh review session before the independent human decision. An advisory implementation review can be skipped. An agent review never substitutes for independent human spec approval.
- **Keep humans in charge.** Don't implement before the owner-approved vision and independently approved spec are merged and the spec author has authorized the exact design. Stop on stale or missing evidence; never post an approval on a human's behalf or merge a pilot PR. The spec author accepts the current head after hands-on testing and CI; a human merges and closes the issue.
