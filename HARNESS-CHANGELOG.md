---
generated:
  by: "claude-code/claude-opus-5-5"
  at: "2026-12-17T11:52:56+00:00"
verified: []
---

# Harness changelog

This log records every change to the harness: the instructions, skills, agents, extensions, scripts and hooks that shape how we work with coding agents. It exists so we can present the changes and the reasons behind them to the whole team. Feature specs under `spec/` and `spec-drafts/` are not harness changes.

Add an entry in the same change that modifies the harness. Newest entries go first. Each entry says what changed, why, what it means for the way we work, and which files it touches.

## 2026-12-17: Script for gate comments and issue tracking

**What:** Added `scripts/sdlc_gate.py`, which posts a gate comment in the documented format and updates the issue's Stage, State and Next action / owner lines. It rejects branch links in place of commit permalinks and a next action without a GitHub owner. `--dry-run` prints the proposed update without publishing.

**Why:** Agents wrote each gate comment and body edit by hand, which repeated the same string handling at every stage and let the format drift.

**Effect on how we work:** `run-harness` and the operating guide point to the script for recording gates. Gate decisions are unchanged: the agent still verifies the evidence, and humans still approve. The script is exempt from scenario checks like the other harness scripts.

**Files:** `scripts/sdlc_gate.py`, `scripts/test_sdlc.py`, `scripts/sdlc_scenarios.py`, `.agents/skills/run-harness/SKILL.md`, `docs/harness.md`, `HARNESS-CHANGELOG.md`

## 2026-12-17: Visual guide to spec approval

**What:** Added a process diagram and issue handoff table to the operating guide, plus a matching flow and examples in the HTML field guide.

**Why:** The team needed to distinguish the tracking issue, the draft submission PR, and the approval PR.

**Effect on how we work:** No gate changes. Keep the issue open across both spec PRs and start design only once the approval PR merges.

**Files:** `README.md`, `docs/harness.md`, `docs/workshops/agentic-sdlc-harness-map.html`, `HARNESS-CHANGELOG.md`

## 2026-12-17: Default placement for feature spec drafts

**What:** Defined how `write-spec` selects a draft path for one feature, and distinguished routine placement from designing or reorganising a spec tree.

**Why:** An unrelated existing spec should not force a path approval for every new feature.

**Effect on how we work:** Use a clearly related domain or default to a kebab-case top-level feature path. Flag the chosen path in the handover. Ask when the choice affects which spec governs the work or requires reorganising existing specs. Independent spec approval is unchanged.

**Files:** `.agents/skills/write-spec/SKILL.md`, `.agents/skills/write-spec/references/spec-tree.md`, `HARNESS-CHANGELOG.md`

## 2026-12-17: Shared workflow for Pi, Claude Code and Copilot

**What:** Added a client-neutral skill guide and short discovery instructions for Claude Code and GitHub Copilot. Scenario CI treats the instruction files as harness changes, not product changes.

**Why:** Agents need the same workflow even when they do not expose Pi's `/skill:` commands or its subagent tool.

**Effect on how we work:** Use the shared skills directly in any client, with the same evidence, stop rules, and human decisions.

**Files:** `docs/agent-workflow.md`, `.claude/rules/workshop-harness.md`, `.github/copilot-instructions.md`, `scripts/sdlc_scenarios.py`, `scripts/test_sdlc.py`, `docs/harness.md`, `README.md`, `HARNESS-CHANGELOG.md`

## 2026-12-17: Workshop pilot from vision to acceptance

**What:** Added stage-routing, vision, planning, delivery and bug skills; a read-only pilot reviewer; feature, bug and PR templates; per-scenario CI evidence and approved-spec protection; and the pilot operating guide and local tests. Updated the existing spec skills to link the issue handoff and validate dedicated approval PRs.

**Why:** The starter stopped after spec approval. The workshop pilot needs a concrete path to a working change that humans can accept without reading implementation code.

**Effect on how we work:** Verify the vision, approved spec and authorized design before building. The spec author accepts the current head from demo, CI and hands-on results. An independent spec approver must post an exact-head GitHub comment for the approval exemption. A maintainer still needs to enable required checks on GitHub.

**Files:** `.agents/skills/`, `.pi/agents/sdlc-reviewer.md`, `.github/`, `scripts/sdlc_spec_guard.py`, `scripts/sdlc_scenarios.py`, `scripts/test_sdlc.py`, `docs/harness.md`, `docs/workshops/agentic-sdlc-harness-map.html`, `README.md`, `HARNESS-CHANGELOG.md`

## 2026-12-16: Shared draft queue and independent approval

**What:** `write-spec` publishes a draft submission PR, and `review-spec` takes its queue from `spec-drafts/` on the remote default branch. A separate approval PR records explicit sign-off from a human who did not author the reviewed draft.

**Why:** A local draft commit was not a reliable handoff. Publishing the draft separately makes it discoverable without treating submission as approval.

**Effect on how we work:** Merge the submission to queue the draft, then ask a teammate to review it. Requested changes go back through submission. Only a merged approval PR changes the governing spec.

**Files:** `.agents/skills/write-spec/SKILL.md`, `.agents/skills/review-spec/SKILL.md`, `README.md`, `HARNESS-CHANGELOG.md`

## 2026-12-16: Spec approvals through pull requests

**What:** After approving a spec, `review-spec` commits the move to `spec/` on a `spec/<path>` branch and opens a pull request titled `Approve spec: <title>`. It never pushes an approval to the default branch.

**Why:** The approval flow did not say how an approved spec reaches the default branch. We want the team to see each approval and merge it deliberately.

**Effect on how we work:** An approved spec governs implementation once its pull request is merged.

**Files:** `.agents/skills/review-spec/SKILL.md`, `README.md`, `HARNESS-CHANGELOG.md`

## 2026-12-16: Reviews scaled to the spec's scope

**What:** The `review-spec` skill now tells the reviewer to scale findings to the draft's stated purpose, scope and time budget. Only guesses that could break the draft's purpose are blocking. Details any reasonable choice would satisfy get a suggested default or are named as the implementer's decision.

**Why:** Our first spec was a two-hour proof of concept. Each of three review rounds found a new set of blocking findings, each a level deeper in implementation detail, and the spec kept growing instead of becoming ready to approve.

**Effect on how we work:** Reviews of small specs should converge in fewer rounds. Leaving a detail to the implementer, said explicitly in the spec, is a valid way to resolve a finding.

**Files:** `.agents/skills/review-spec/SKILL.md`, `HARNESS-CHANGELOG.md`

## 2026-12-16: Spec drafts and approval queue

**What:** New specs and amendments are written as drafts under `spec-drafts/` and committed. The `review-spec` skill lists the drafts awaiting approval and goes through them one at a time: agent review, then the human fixes, approves or skips. An approved draft gets the human's `verified` entry and moves to the same path under `spec/`.

**Why:** A spec in `spec/` looked approved as soon as it was written. We want approved and unapproved specs to be separate, drafts to be shared through the repository, and approval to be a clear human step.

**Effect on how we work:** Only specs under `spec/` govern implementation. To approve specs, run `review-spec` and go through the queue. Approval is one commit per spec (`Approve spec: <title>`).

**Files:** `.agents/skills/write-spec/SKILL.md`, `.agents/skills/review-spec/SKILL.md`, `AGENTS.md`, `README.md`

## 2026-12-16: Harness changelog

**What:** This file, and the rule that every harness change adds an entry here.

**Why:** We want to present the harness changes and their reasons to the whole team later. Git history shows what changed but rarely why, or how the way we work changed.

**Effect on how we work:** Whoever changes the harness, human or agent, adds an entry here in the same change. The rule is in the ALWAYS list of `AGENTS.md`, so agents follow it without being reminded.

**Files:** `HARNESS-CHANGELOG.md`, `AGENTS.md`, `README.md`

## 2026-12-16: Spec review before human verification

**What:** A new `review-spec` skill that reviews a draft spec and reports findings as blocking, should fix or note. If the same session wrote the spec, the review runs in a fresh-context subagent.

**Why:** Our first spec (watched filter) had no step between drafting and human verification. The writer cannot see its own assumptions. The first review found three blocking gaps the writer had missed or left implicit: no data source, an ambiguous constraint and an undefined "watched to the end".

**Effect on how we work:** Specs now go through write → agent review → fix or decide → human verification. The reviewer never edits the spec or records verification; only a human adds a `verified` entry.

**Files:** `.agents/skills/review-spec/SKILL.md`, `README.md`

## 2026-12-16: Harness inconsistencies fixed

**What:** The write-spec skill now uses the `spec/` path from `AGENTS.md` instead of `specs/`. A context map typo and a reference to a non-existent `docs/` folder were removed from `AGENTS.md`. The README no longer mentions a devcontainer, and a leftover test file was removed.

**Why:** The imported starter disagreed with itself, which would lead agents to write specs in the wrong place.

**Effect on how we work:** Specs live in `spec/<feature>/spec.md`.

**Files:** `.agents/skills/write-spec/`, `AGENTS.md`, `README.md` (commit `87fe0a8`)

## 2026-12-16: Starter harness imported

**What:** The Futu Agentic SDLC Starter: project instructions, the write-spec and markdown-writer skills, the Pi subagent extension, the OKF metadata check and its Lefthook hook.

**Why:** A starting point for practising agentic SDLC.

**Effect on how we work:** Specs are written with write-spec, and Markdown files carry `generated` and `verified` metadata.

**Files:** `AGENTS.md`, `.agents/skills/`, `.pi/extensions/subagent/`, `scripts/check-okf.sh`, `lefthook.yml` (commit `25cbf94`)
