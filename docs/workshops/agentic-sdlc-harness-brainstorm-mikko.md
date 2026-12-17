---
generated:
  by: "pi/gpt-6.2-sol"
  at: "2026-12-17T10:28:40+00:00"
---

# First thoughts on the agentic SDLC harness

Individual brainstorm notes for the [workshop](agentic-sdlc-harness.md). These are initial ideas, not an agreed design or specification.

- **Start with a short product vision.** Every new project using the harness should start with a short document describing what we're about to build. There should be a skill to help write it. The agent should refuse to start other project work until a human has approved the vision.
- **Keep feature specs focused.** A feature should describe a specific thing the app needs to do. The harness should help keep features to a reasonable size and split ones that are too broad. Borrow ideas from the existing `write-spec` skill where useful.
- **Check the feature before breaking it into tasks.** There should probably be a skill that checks whether the feature description is adequate before the agent creates tasks from it. Each feature can produce several small, concrete tasks, such as implementation steps or tests.
- **Make design a gate before implementation.** Agents should enforce the gates so work follows the same process each time. In particular, they shouldn't start implementation until there's a design. Record architectural decisions in architecture decision records (ADRs).
- **Define and enforce what it means to pass each gate.** Every gate needs an explicit definition of done. Track whether the criteria are met and record the evidence and any required approval. The agent must block progression until the gate is recorded as passed.
- **Let agents implement largely on their own.** Once the required gates are cleared, the harness should let an agent do the implementation without a human steering every step.
- **Use Markdown and GitHub Issues.** Use Markdown for project documents and GitHub Issues to manage the work. Link them so it's easy to trace a task back to its feature.
- **Document what happens at each stage.** The harness documentation should say what artifacts each stage produces, who produces them, and whether a human needs to provide input or approval.
- **Show the process in a standalone interactive HTML file.** Make the workflow something people can explore, including its stages, artifacts, and human approval points.
- **Write a software factory onboarding guide.** Describe how work gets done on the project from the perspective of a new team member: where to start, what agents and humans do, and where to find the work and its documentation.
- **Close the loop after human testing.** When a human tests a completed task or feature, record what they found and what went wrong so the harness can learn from those findings and help avoid repeat mistakes.
