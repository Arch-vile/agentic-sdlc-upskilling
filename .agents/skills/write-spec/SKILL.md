---
name: write-spec
description: Draft a new feature spec or amendment and submit it for human review, resolve questions about expected behaviour, or propose how to organise a repository’s specs.
generated:
  by: "pi/gpt-6.2-sol"
  at: "2026-12-17T11:24:19+00:00"
verified: []
---

# Write a living spec

A living spec tells a reader what one feature is for and how it should behave.

## Decide what to write

For pilot product work, follow [run-harness](../run-harness/SKILL.md): verify the merged owner-approved vision first and link the feature issue. If there is no approved vision, stop at `write-vision`.

Read the request, the governing spec and its neighbours, and enough of the implementation to understand what happens today.

Write every new spec and every amendment as a draft under `spec-drafts/`, at the path it will have under `spec/`. Approved specs under `spec/` change only when a draft is approved with the [review-spec skill](../review-spec/SKILL.md).

- When the user changes the expected behaviour, copy `spec/<path>/spec.md` to `spec-drafts/<path>/spec.md` and amend the copy. If a draft already exists there, amend the draft. If the spec already covers the request, point to the relevant passage.
- For a new feature, pick the path without asking for routine confirmation. If the feature clearly belongs under an existing domain, use `spec-drafts/<domain>/<feature>/spec.md`; otherwise use `spec-drafts/<feature>/spec.md`, even if unrelated domains already exist. Use kebab-case names based on behaviour, not technology. Note the chosen path in the handover. Ask only if plausible placements would change which existing spec governs the work or if the change requires reorganising existing specs.
- When the code and spec disagree and intent is unclear, give a concrete example that distinguishes the outcomes. Ask which is intended. Preserve the disputed text and code until the user decides. Leave unsettled new rules unwritten.
- When asked how to organise a repository’s specs, use the [guide to organising specs](references/spec-tree.md). Propose paths and explain what each spec would cover. Create the files once the user approves the layout.

## Write the spec

Use the feature name as the title. Take the required headings, their order and the scenario syntax from [template.md](template.md).

- Explain the situation that makes the feature necessary and the reasoning behind its consequential choices. Usually use one or two short paragraphs: establish the problem, then explain the relevant consequence, constraint or trade-off. A narrow feature may need less; there is no paragraph quota. Ground the rationale in the brief, governing specs and agreed decisions. Surface missing reasoning in the handover instead of inventing motivations. Keep durable reasons in Context and enforceable rules in Blueprint.
- State the agreed behaviour. In a Blueprint, state general rules directly. Use `### Architecture` to explain responsibilities or interfaces and `### Constraints` for limits or rules that hold across cases. Either is optional. Link to a source file or schema when it answers a reader’s question.
- Give each scenario a name, a starting condition, an action or event and an observable outcome. When the template uses fenced Gherkin, keep the scenarios in one block and repeat the spec title after `Feature:`. Keep boundary examples that show what happens at or beyond a limit.

Use the brief, governing spec and explicit decisions to establish expected behaviour. Put undecided outcomes in the handover. Carry a regression guardrail forward as a general rule or as the outcome of a particular action. For example, keeping a details panel open after switching projects belongs in the switching scenario. Preserve distinct promises from older checklists. Keep acceptance criteria, checkboxes, task lists and test instructions out of specs.

Choose the form that makes meaning and gaps easiest for humans and agents to inspect with the least repetition. Prefer short prose for rationale, tables for comparisons and mappings, Mermaid for relationships and flows, Gherkin for behaviour under conditions, and links for authoritative definitions. Use sentences or lists when sufficient; no spec needs every format. Each representation must contribute distinct information. Keep a general rule when examples alone cannot establish its scope. Read [writing examples](references/writing.md) when choosing forms or developing a rationale.

Split out a part when it can change independently. Link parent and child both ways. Use the [guide to splitting specs](references/splitting.md) for child specs and bulky attachments.

## Record provenance

Every spec must include the Open Knowledge Format fields `generated` and `verified` in its frontmatter. Preserve any additional fields the project uses. For a substantive edit, including a rewrite from an older format into rules and examples, record the actual producer and current RFC 3339 time in `generated`. Formatting and link repairs preserve generation metadata. Use the same provenance on written proposals and Markdown attachments.

A new spec starts with `verified: []`. When editing an existing spec, carry its latest human check into `verified`, including one recorded under the older `reviewed_by` field. Use `by: human:<id>` and keep the original date precision. A new human check replaces that entry. It covers the text only when dated at or after generation. Report gaps in attribution.

## Submit for review

1. Run host checks and confirm the human author or co-authors and their `human:<id>` identifiers. `generated.by` identifies the producer, not the human author.
2. Commit only the draft and its supporting files on a dedicated branch based on the remote default branch, such as `spec-draft/<path>`. Reuse the branch for an open submission PR for this draft. Inspect the PR diff before pushing; it must not include unrelated changes, implementation, or files under `spec/`.
3. Push the branch and open (or update) a pull request to the default branch titled `Submit spec draft: <title>`. List the human authors (including their GitHub logins for the pilot), the draft path, open decisions and any checks that could not run. For the pilot, link the feature issue from the PR and link the submission PR from the issue without closing it. If you cannot publish, report what remains local and give the author the next step. Never push directly to the default branch or merge the PR yourself.
4. Hand over the PR link. Explain that merging this submission only puts the draft in the shared **pending review** queue under `spec-drafts/`; it does not approve it. Ask a teammate who did not author the draft to use `/skill:review-spec` after it lands. If the draft was returned for changes, publish the revision the same way and request a new review.

Do not record an approval in this skill. Implement only from an approved spec under `spec/` on the default branch, and only with explicit authorization.
