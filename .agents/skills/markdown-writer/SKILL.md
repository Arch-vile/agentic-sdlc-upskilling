---
name: markdown-writer
description: "Maintain OKF trust front matter (generated, verified) when writing Markdown or MDX in this repository. Apply whenever creating or editing any .md or .mdx file."
generated:
  by: "claude-code/claude-fable-5-2"
  at: "2026-12-04T08:45:04+00:00"
verified:
  - by: "human:ville.takanen"
    at: "2026-12-04T08:45:04+00:00"
---

# Markdown Writer

Apply this whenever you create or edit a Markdown (`.md`) or MDX (`.mdx`) file in this repository. The fields follow the [Open Knowledge Format](https://okf.md/spec/): `generated` says who produced the current content; `verified` says which humans confirmed it.

## Rule

Every time you create or edit a document, set `generated` to yourself and the current time. If the document has no front matter, add the block as the very first lines of the file:

```yaml
---
generated:
  by: "<harness>/<model-id>"
  at: "<ISO 8601 datetime with UTC offset>"
---
```

If `generated` already exists, replace its `by` and `at` with the new values. `generated` is a single value describing the current content, not a change history; Git keeps the history.

- `generated.by` — the producer of this revision. For an agent, the harness and the actual runtime model identifier, `<harness>/<model-id>`. Read both from your runtime; never copy a name from an example or hardcode one.
- `generated.at` — when this revision was written, as a full datetime with an explicit offset, for example `2026-11-23T13:11:45+02:00`. To get a timestamp in UTC on macOS or Linux, run `date -u '+%Y-%m-%dT%H:%M:%S+00:00'`.

## Verification

`verified` records human confirmation only. Each entry's `by` is `human:<id>`; never add agent, model, `process:`, or CI entries.

```yaml
verified:
  - by: "human:<id>"
    at: "<ISO 8601 datetime with UTC offset>"
```

- Add an entry only after a human has actually read and confirmed the document and given their identity and time. Never pre-fill or infer it.
- `at` is a full datetime with an explicit offset, never a bare date.
- Keep existing entries when you edit. A verification counts only when its `at` is equal to or later than `generated.at`, so your edit makes earlier verifications stale until a human confirms again. Do not remove or re-date them.
- Further verifications append entries to the list.

## Boundaries

- Only these two OKF fields. No title, tags, status, description, or other keys; date, versions, and scope belong in the body. Keep any keys already present that you did not add.
- Do not merge these fields into front matter owned by other tooling, such as a skill's `name`/`description`.
- Do not edit vendored or generated Markdown just to add front matter. Change the source instead, where appropriate.
- `CLAUDE.md` is a symlink to `AGENTS.md`. Do not edit either without explicit authorization, and present the proposed diff before writing it.
- Missing front matter in existing files is acceptable; add it when you next write the file, subject to the boundaries above.
