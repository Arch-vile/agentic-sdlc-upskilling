---
generated:
  by: "pi/gpt-6.2-sol"
  at: "2026-12-17T10:02:08+00:00"
---

# Workshop: Build and trial an agentic software development harness

We have **2½ hours** to design a harness for agent-driven software development, have an agent build it, and try it on a small application. We won't write every skill, instruction, or configuration file by hand. Our job is to agree on how the workflow should work and what evidence we need to trust it. The agent's job is to implement and document it.

This brief is a starting point for the workshop, not the agreed harness specification.

## Workshop sequence

1. **Brainstorm individually (15 minutes).** Each team member spends 15 minutes dictating rough ideas to an agent. Do this in parallel. Don't worry about polish; focus on the workflow, the gates, and what you'd want to see before approving work.
2. **Combine the ideas into a specification.** Give the notes to an agent and ask it to produce one coherent harness specification. If proposals contradict each other or leave an important decision open, the agent should ask the team rather than silently pick an answer. Agree on the specification before implementation starts.
3. **Let the agent build and document the harness.** Give the agent authority to implement the agreed design, including skills, agent instructions, and configuration. Ask it to document what each skill does, when to use it, and how work moves through the process. Implementation authority doesn't remove the human approval gates defined in the specification.
4. **Use the harness on a real application.** Once the harness is ready, use it to develop the small web app described below. Keep the scope small enough to exercise the workflow during the workshop.

## What to think about during the brainstorm

- **From idea to feature specification.** How does someone submit a rough idea? How does an agent resolve questions, turn the idea into a feature specification, and hand it off for approval? For each gate, decide who makes the decision, what evidence they need, and what happens when the work isn't ready to proceed.
- **The full software development lifecycle.** Cover intake, specification, design, implementation, testing, release, and maintenance. Decide where agents can work independently, where another agent should check their work, and where a human decision is needed.
- **Quality control without human code review.** Humans are not expected to read code. Decide what they should review instead: for example, acceptance criteria, a working demo, test results tied to the specification, or a summary of remaining risks. Make it clear which decisions humans own and which checks agents own.
- **Work tracking and documentation.** Use GitHub Issues to organize work and Markdown for specifications, decisions, and process documentation. Decide what belongs in an issue versus a repository document, and how to link them so people can tell what state the work is in and why.
- **Bug reporting.** Include a skill that helps agents file actionable bug reports in GitHub Issues. At a minimum, capture expected and actual behavior, the circumstances in which it was observed, and any relevant links or evidence. Decide how a report gets triaged and how a fix gets verified.

## Trial application: development status dashboard

Build a simple web app that answers three questions: **What's under development? What features are planned or in progress? Where is each feature in the workflow?**

Use the dashboard as a trial for the harness itself. Can agents take a small feature from a rough idea through specification, design, implementation, and testing without someone steering every step? Can a human see what's blocked or awaiting a decision and review the evidence without opening the code? Record any unclear handoffs or missing skills as follow-up work.
