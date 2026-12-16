---
generated:
  by: "pi/gpt-6.2-sol"
  at: "2026-12-16T12:47:25+00:00"
---

# Agentic SDLC Upskilling

This repository uses the Futu Agentic SDLC Starter to practice specifying, building, and reviewing changes with coding agents. The starter provides building blocks, not a fully wired workflow.

## Get started with Pi

1. Run `pi` from the repository root on your host, with access to a model. Review the project extension before trusting the project if Pi asks.
2. **Submit a draft.** The author uses `/skill:write-spec` to write a new spec or amendment under `spec-drafts/` and publish a submission PR. Merging this PR puts the draft in the shared **pending review** queue; it does not change `spec/` or approve the draft.
3. **Review and approve.** A teammate who did not author the draft uses `/skill:review-spec` to pick it from the default branch's queue. The agent reports findings; the human requests changes, approves the reviewed revision, or skips it. If changes are requested, the author submits a revised draft for another review.
4. **Merge the approval.** The approval PR records the independent human's sign-off in `verified` and moves the draft into `spec/`. Only after that PR is merged does the new or amended spec govern implementation.

Pi discovers these skills and `/skill:markdown-writer` in [`.agents/skills/`](.agents/skills/).

Every change to the harness (instructions, skills, agents, extensions, scripts and hooks) gets an entry in [`HARNESS-CHANGELOG.md`](HARNESS-CHANGELOG.md) in the same change, so we can present the changes to the team.

Project instructions live in [`AGENTS.md`](AGENTS.md). If Pi is already running, use `/reload` to pick up the imported skills and extension.

## Markdown check

Run `sh scripts/check-okf.sh` to check tracked Markdown for OKF authorship metadata. Missing metadata produces warnings, not errors. To run it automatically at commit time, [install Lefthook](https://lefthook.dev/install/) and run `lefthook install` from the repository root. The optional blocking critic-receipt gate is not enabled.
