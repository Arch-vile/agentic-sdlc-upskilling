---
generated:
  by: "copilot/claude-opus-5.5"
  at: "2026-12-17T10:33:23+00:00"
---

# Brainstorm notes: acceptance gate (Emmi)

Humans don't write or review code. A change is merged only when its author can trust it based on the evidence below.

## Evidence in every implementation PR

| Evidence | Provided by | Notes |
| --- | --- | --- |
| Test results | CI | Pass or fail for each spec scenario; the agent cannot report results itself |
| Demo | Implementing agent | Screenshots or a short video of each scenario; the agent chooses the format |
| Hands-on testing | Spec author | Local run instructions and test steps based on the spec scenarios, in the PR |
| Remaining risks | Implementing agent | Assumptions, untested areas and known limitations |
| Spec unchanged | CI | Fails if an implementation PR modifies `spec/`; approval PRs (`spec/<path>` branches) are exempt |

## Decisions

- **Who accepts:** the person who wrote the spec tests the change and accepts it.
- **Problems found during testing:** the agent fixes them in the same PR, and all the evidence is produced again.
- **Risks:** the spec author decides whether each risk blocks the merge.
- **Spec gaps found while building:** the agent stops and sends a spec amendment through `write-spec`; it never edits `spec/` in an implementation PR.

## Open for the team

- Should an independent agent check the work against the spec before the human sees it?
- If the author accepts the work alone, nobody else checks it. Is that acceptable for implementation, given that specs need approval from someone else?
