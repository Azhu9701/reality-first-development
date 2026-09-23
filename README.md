# Reality-First Development

**Reality before abstraction. Practice before architecture. Contradictions drive evolution.**

An open, lightweight development method for Agents working on systems that describe or affect the real world. Maintained as a companion to AIMAN Robotics World.

This repository defines the **development decision loop**: inspect reality, state evidence and uncertainty, make the smallest useful change, and verify it. It does not define a second World Model standard or publish an AIMAN service implementation. For World Model semantics and the `WORLD.md` convention, see the public [Industry World Model](https://github.com/Azhu9701/industry-world-model) specification and its [conformance guide](https://github.com/Azhu9701/industry-world-model/blob/main/CONFORMANCE.md).

## Start here

1. Read [AGENT_GUIDE.md](AGENT_GUIDE.md) before planning a change.
2. Use the [Decision Packet schema](schemas/decision.schema.json) for non-trivial decisions.
3. Compare with the [examples](examples/) and the machine-readable [protocol](protocol/).
4. Run the dependency-free example check:

   ```bash
   python3 tools/validate_examples.py
   ```

The examples are synthetic. The validator checks the shipped protocol and decision examples; it is not a general JSON Schema validator.

## Working loop

```text
Observed reality
  -> minimal useful data
  -> fundamentals: identity, time, evidence, unknowns, lifecycle, authority
  -> smallest effective change
  -> focused verification
  -> real use
  -> contradictions and revision
```

## Repository map

- [OPEN_SOURCE_SCOPE.md](OPEN_SOURCE_SCOPE.md) — what this repository includes and excludes.
- [WORLD_MODEL.md](WORLD_MODEL.md) — how this method relates to the separate World Model specification.
- [AGENT_GUIDE.md](AGENT_GUIDE.md) — practical Agent workflow.
- `protocol/` — JSON-compatible YAML describing the method.
- `schemas/` — JSON Schema for a decision packet and its parts.
- `examples/` — synthetic software and robotics decision packets.
- `tools/validate_examples.py` — small standard-library check.
- [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md) — contribution and disclosure guidance.

## 中文摘要

Reality-First Development 是一套面向 Agent 的轻量开发方法：先核对现实与证据，再明确未知、身份、时间和权限，最后选择最小有效修改并做针对性验证。它是 AIMAN Robotics World 的方法配套，不是生产站点、运行时或另一套 World Model 标准。World Model 语义请以公开的 [Industry World Model 规范](https://github.com/Azhu9701/industry-world-model)为准。

所有示例均为虚构数据。仓库公开范围和明确排除项见 [OPEN_SOURCE_SCOPE.md](OPEN_SOURCE_SCOPE.md)。

## License

MIT. See [LICENSE](LICENSE).
