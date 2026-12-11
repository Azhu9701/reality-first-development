# Agent entry point

This repository contains the Reality-First Development method, not an AIMAN runtime.

## Portable engineering principles

- **Reality first.** Inspect the actual problem, current implementation, constraints, evidence and unknowns before deciding. Do not treat historical design as unquestionable.
- **Think in orders of magnitude (100× Thinking).** Ask whether the work can be eliminated at its source. Prefer eliminating unnecessary work, removing proven redundancy, reusing existing capabilities, consolidating duplication and simplifying before adding new components. For substantial bottlenecks, consider fundamentally different approaches rather than only incremental tuning.
- **One authority, many projections.** Keep one authoritative owner for each fact and business invariant within its scope. Derive read models, caches and compatibility views where practical; avoid permanent parallel sources of truth. Preserve justified redundancy, isolation and auditability.
- **Prevent classes of failures.** When a problem repeats, examine the root model, boundaries and workflow. Where appropriate, encode the fix as an invariant, regression test, property test or reusable capability.
- **Measure reality, not ambition.** A 100× gain is an exploration target, not a quota or a claim of achieved performance. Compare like-for-like baselines and results; distinguish measured, estimated and unknown outcomes. Preserve correctness, functionality, evidence, history, security, data integrity, user experience and recovery paths.
- **Keep scope proportional.** Small tasks should remain small. Larger redesigns require appropriate evidence, authorization and verification. Do not override repository constraints or invent new permissions. Before delivery, check whether the root cause is resolved and unnecessary complexity has been introduced.

These principles are reusable across projects. The detailed decision and verification workflow is in [AGENT_GUIDE.md](AGENT_GUIDE.md).

## Repository-specific instructions

1. Read [AGENT_GUIDE.md](AGENT_GUIDE.md) and [OPEN_SOURCE_SCOPE.md](OPEN_SOURCE_SCOPE.md).
2. Read the relevant `protocol/` document and schema before editing them.
3. Keep examples synthetic and do not add excluded production material.
4. Run `python3 tools/validate_examples.py` after changes to protocol examples or the checker.

The public World Model specification is maintained separately in [industry-world-model](https://github.com/Azhu9701/industry-world-model).
