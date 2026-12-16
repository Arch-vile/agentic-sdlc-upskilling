---
generated:
  by: "claude-code/claude-opus-5-5"
  at: "2026-12-16T12:34:22+00:00"
---

# Agentic SDLC Upskilling

This repository uses the Futu Agentic SDLC Starter to practice specifying, building, and reviewing changes with coding agents. The starter provides building blocks, not a fully wired workflow.

## Get started with Pi

1. Run `pi` from the repository root on your host, with access to a model. Review the project extension before trusting the project if Pi asks.
2. Use `/skill:write-spec` to draft a new feature spec or an amendment. The draft goes to `spec-drafts/`, at the path it will have under `spec/`, and is committed. Use `/skill:markdown-writer` to maintain Markdown authorship metadata. Pi discovers the skills in [`.agents/skills/`](.agents/skills/).
3. Use `/skill:review-spec` to list the drafts awaiting approval and go through them one at a time. Each draft gets an agent review, in a fresh-context subagent through the [subagent extension](.pi/extensions/subagent/) when the same session wrote it. A human then fixes, approves or skips it. An approved draft records the human's check in `verified`, moves to `spec/` and is published through a pull request. Only specs under `spec/` on the default branch govern implementation. This repository does not yet include project agent definitions.

Every change to the harness (instructions, skills, agents, extensions, scripts and hooks) gets an entry in [`HARNESS-CHANGELOG.md`](HARNESS-CHANGELOG.md) in the same change, so we can present the changes to the team.

Project instructions live in [`AGENTS.md`](AGENTS.md). If Pi is already running, use `/reload` to pick up the imported skills and extension.

## Markdown check

Run `sh scripts/check-okf.sh` to check tracked Markdown for OKF authorship metadata. Missing metadata produces warnings, not errors. To run it automatically at commit time, [install Lefthook](https://lefthook.dev/install/) and run `lefthook install` from the repository root. The optional blocking critic-receipt gate is not enabled.
