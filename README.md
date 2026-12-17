---
generated:
  by: "copilot-sdk/unknown-model"
  at: "2026-12-17T13:58:44+02:00"
---

# Agentic SDLC Upskilling

This repository uses the Futu Agentic SDLC Starter to practice specifying, building, and reviewing changes with coding agents. The workshop harness covers vision, specification, design, implementation and hands-on acceptance. See the [pilot operating guide](docs/harness.md) for what agents and humans do, how to enable merge checks in GitHub, and how to trial the status dashboard in this repository.

Using Claude Code, GitHub Copilot, or another client? Follow the [shared agent workflow](docs/agent-workflow.md). The same skills work as Markdown instructions even when your client has no skill command.

## Run the web app locally

Prerequisite: [Node.js 24 LTS](https://nodejs.org/) with npm.

1. Run `npm ci` from the repository root.
2. Run `npm run dev`.
3. Open <http://localhost:8000> in a browser. The page shows `Hello, world!`; no sign-in is needed.

Port 8000 is fixed: if it is busy, the command fails instead of picking another port. Set the `PORT` environment variable to use a different one. Run the browser check with `npx playwright install chromium` once, then `npm run test:scenarios`.

## How a new spec gets approved

**One GitHub feature issue, two spec pull requests.** Keep the issue open to track who acts next and link the evidence. The first PR queues the draft in `spec-drafts/`; the second records independent human approval and moves the draft into `spec/`. Only merging the second PR makes the spec govern the work.

See the [process diagram and handoffs](docs/harness.md#how-a-new-spec-moves-from-issue-to-approval) or open the [HTML field guide](docs/workshops/agentic-sdlc-harness-map.html#spec-flow) in a browser.

## Get started with Pi

1. Run `pi` from the repository root on your host with model access and authenticated GitHub CLI access. Review the project extension before trusting the project if Pi asks.
2. Run `/skill:run-harness` with a rough idea or an existing feature issue. For the dashboard, begin with `/skill:write-vision` and get the project owner's approval on a dedicated PR.
3. After the vision lands, use `/skill:write-spec` and `/skill:review-spec` for the two-PR draft submission and independent approval workflow. Only the merged approval PR changes the governing spec.
4. Use `/skill:plan-feature` to request authorization for a concrete design, then `/skill:deliver-feature` to implement and produce the evidence for the spec author to accept. Use `/skill:file-bug` to report and triage defects.

Pi discovers these skills and `/skill:markdown-writer` in [`.agents/skills/`](.agents/skills/). Locally check the harness with `python3 -B -m unittest discover -s scripts -p test_sdlc.py`.

Every change to the harness (instructions, skills, agents, extensions, scripts and hooks) gets an entry in [`HARNESS-CHANGELOG.md`](HARNESS-CHANGELOG.md) in the same change, so we can present the changes to the team.

Project instructions live in [`AGENTS.md`](AGENTS.md). If Pi is already running, use `/reload` to pick up the imported skills and extension.

## Markdown check

Run `sh scripts/check-okf.sh` to check tracked Markdown for OKF authorship metadata. Missing metadata produces warnings, not errors. To run it automatically at commit time, [install Lefthook](https://lefthook.dev/install/) and run `lefthook install` from the repository root. The optional blocking critic-receipt gate is not enabled.
