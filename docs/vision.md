---
generated:
  by: "pi/gpt-6.2-sol"
  at: "2026-12-17T11:17:00+00:00"
---

# Product vision: Harness status dashboard

Project owner: [@Arch-vile](https://github.com/Arch-vile)

## Who it serves

Product owners and lead developers who need to follow feature progress in a project using the agentic SDLC harness.

## The problem

To answer “Where does this feature stand, and what needs to happen next?”, people have to piece together GitHub issues, pull requests, specs, designs, and approval comments. An issue can look ready even when the approval it depends on is missing or refers to an older revision.

## What success looks like

From one view, a product owner or lead developer can tell what stage a feature is in and, if it is blocked, what needs to happen next and who needs to act. They can open the source evidence directly rather than taking the dashboard's status on trust. GitHub and the repository remain the sources of truth.

The first pilot succeeds when a product owner or lead developer can use the dashboard to answer those questions for one real feature, including a blocked state, without having to reconstruct its status from multiple pages.

## Out of scope for the pilot

The dashboard is read-only. It does not replace GitHub Issues, edit workflow state, record approvals, or merge pull requests. The pilot focuses on one repository's harness workflow, not cross-project reporting or general-purpose project management.
