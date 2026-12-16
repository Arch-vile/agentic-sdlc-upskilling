---
generated:
  by: "human:ville.takanen"
  at: "2026-12-03T06:08:32+00:00"
verified:
  - by: "human:ville.takanen"
    at: "2026-12-03T06:08:32+00:00"
---

# Futu Agentic SDLC Starter

A starter scaffold for Agentic SDLC practices


**NEVER**
- Edit this file, without an explicit instruction from a human.

**ASK**

- When adding a dependency /or a build tool
- When implementing or delegating a product change, where no spec is governing the product feature, or spec verification predates latest change

**ALWAYS**
- Print exact diff, when this file is edited by an Agent
- Flag any changes done to specs, during implementation

## Context map

Specifications are stored by feature domain:yes.,

```yaml
spec/:
  <feature-domain>/:
    spec.md: Feature specification
    # Optional supporting files, e.g. sample CSV data or an API schema.
    <sub-feature>/:
      spec.md: Sub-feature specification
docs/: this is for starter documentation
```
