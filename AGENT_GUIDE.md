# Agent Guide

Use this workflow before making a non-trivial change to software or a model of the real world.

## 1. Inspect first

- Read the task, the repository's instructions, and the current implementation or data.
- Identify what is directly observed, what evidence supports it, and what remains unknown.
- Find existing helpers, schemas, and caller paths before proposing a new abstraction.

## 2. State value and boundaries

- Explain the user value in concrete terms.
- Identify the relevant identity, time, evidence, null semantics, lifecycle, and authority boundaries.
- Treat unknown, conflicting, stale, and proposed information as distinct where it matters.
- Do not infer that a missing record means the real-world entity or event does not exist.

## 3. Choose the smallest effective change

- Decide whether the problem is in data, a model, software, or governance.
- Prefer one shared fix at the point through which affected callers pass.
- Defer speculative abstractions and name the condition that would justify them.
- Do not change canonical facts or trigger external side effects without the applicable authorization and review path.

## 4. Verify and report

- Run the narrowest check that can fail if the changed behavior is wrong.
- Read back changed state when a write or contribution occurred.
- Report what was observed, changed, verified, and left unknown.
- If evidence or success criteria are missing, stop at a proposal and state the gap.

For a structured record of a non-trivial decision, use [`schemas/decision.schema.json`](schemas/decision.schema.json). The packet records reasoning and checks; it does not grant write authority.
