---
name: file-bug
description: "Report and triage an observed pilot defect in GitHub Issues, or record acceptance feedback on the current PR."
generated:
  by: "pi/gpt-6.2-sol"
  at: "2026-12-17T10:56:40+00:00"
---

# File and triage a bug

Read [the operating guide](../../../docs/harness.md) and [the bug form](../../../.github/ISSUE_TEMPLATE/bug.yml). Search existing issues first. If this surfaced during hands-on acceptance, record it on the current PR and linked feature issue; use `deliver-feature` for a fix there. For later defects, file a GitHub bug issue (or add evidence to an existing one). Include concise expected versus actual behavior, minimal reproduction steps, frequency, environment, affected commit/release if known, and relevant links or redacted screenshots/logs. Link the approved scenario or rule and the original PR if known. Mark unknowns and ask only for what is needed to reproduce or triage; do not guess outcomes or expose credentials or personal data.

Compare the observation with the approved spec: a clear divergence is a regression. Record the governing revision, identify the human spec author and next owner, and send it through fix design/authorization, regression testing, CI and author acceptance. If behavior is new, unclear or not specified, stop and send it to `write-spec` for an amendment and independent approval. If there is not enough evidence, mark the issue blocked pending a concrete reproduction or decision. Filing an issue is not authorization to fix it. Return the issue URL, or the draft report if publishing is unavailable.
