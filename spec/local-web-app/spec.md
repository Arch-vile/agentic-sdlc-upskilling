---
generated:
  by: "pi/gpt-6.2-sol"
  at: "2026-12-17T11:24:55+00:00"
verified:
  - by: "human:neealaa"
    at: "2026-12-17T11:37:11+00:00"
---

# Run the web app locally

## Context

The harness dashboard team needs a working starting point so teammates can develop against the same local setup. A greeting page gives them a quick way to confirm that the app starts and that a browser can reach it before dashboard work begins. This first step is tracked in [feature issue #9](https://github.com/Arch-vile/agentic-sdlc-upskilling/issues/9).

## Blueprint

The repository documents the prerequisites, how to start the web app locally, and which local URL to open. Opening that URL in a browser shows the text `Hello, world!` without requiring a GitHub account or credentials.

This feature does not include dashboard views, GitHub integration, or deployment. The runtime, tooling, and port are design decisions.

## Scenarios

```gherkin
Feature: Run the web app locally

  Scenario: Open the greeting from a local checkout
    Given a teammate has a fresh checkout and the documented prerequisites
    When they follow the repository's instructions to start the app and open its local URL in a browser
    Then the page displays "Hello, world!" without asking them to sign in
```
