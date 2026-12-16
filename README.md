---
generated:
  by: "pi/gpt-6.2-sol"
  at: "2026-12-16T11:16:48+00:00"
---

# Agentic SDLC Upskilling

This repository uses the Futu Agentic SDLC Starter to practice specifying, building, and reviewing changes with coding agents. The starter provides building blocks, not a fully wired workflow.

## Get started with Pi

1. Run `pi` from the repository root on your host or in the devcontainer, with access to a model. Review the project extension before trusting the project if Pi asks.
2. Use `/skill:write-spec` to draft or update a feature spec under `spec/`, or `/skill:markdown-writer` to maintain Markdown authorship metadata. Pi discovers both skills in [`.agents/skills/`](.agents/skills/).
3. The [subagent extension](.pi/extensions/subagent/) lets Pi delegate work in separate sessions, but this repository does not yet include project agent definitions or a ready-made review loop.

Project instructions live in [`AGENTS.md`](AGENTS.md). If Pi is already running, use `/reload` to pick up the imported skills and extension.

## Markdown check

Run `sh scripts/check-okf.sh` to check tracked Markdown for OKF authorship metadata. Missing metadata produces warnings, not errors. To run it automatically at commit time, [install Lefthook](https://lefthook.dev/install/) and run `lefthook install` from the repository root. The optional blocking critic-receipt gate is not enabled.
