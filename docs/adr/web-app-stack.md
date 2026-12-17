---
generated:
  by: "claude-code/claude-opus-5-5"
  at: "2026-12-17T11:45:27+00:00"
---

# ADR: Web app stack

Status: proposed, awaiting spec author authorization on [issue #9](https://github.com/Arch-vile/agentic-sdlc-upskilling/issues/9).

## Context

The [local web app spec](https://github.com/Arch-vile/agentic-sdlc-upskilling/blob/838ddbc4e5ab4c33114772d5e16d1d91b5c05cdc/spec/local-web-app/spec.md) leaves the runtime, tooling and port to design. This first feature sets the stack the harness status dashboard will be built on. The repository has no application code yet; the harness scripts use Python 3.

## Decision

Build the web app as a React single-page app with Vite on Node.js 24 LTS, managed with npm. Test browser-visible behavior with Playwright. Serve locally on port 8000.

## Consequences

- Contributors need Node.js and npm in addition to Python for the harness scripts.
- The scenario CI workflow needs Node and Chromium setup, which adds install time and a browser download to product PRs.
- React and Vite give the dashboard a common component model and a fast dev server. A later feature that needs server-side data, such as reading GitHub, will need its own design decision about where that code runs.
