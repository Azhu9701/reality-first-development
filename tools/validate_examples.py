#!/usr/bin/env python3
"""Dependency-free checks for the shipped Reality-First examples."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "observed_reality", "user_value", "minimal_useful_data", "fundamentals",
    "change_type", "smallest_effective_change", "deferred_abstractions",
    "validation", "success_criteria",
}
FUNDAMENTALS = {"identity", "time", "evidence", "null_semantics", "lifecycle", "authority"}


def load(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    assert isinstance(value, dict), f"{path} must contain a JSON object"
    return value


def validate_packet(packet):
    # ponytail: checks this small packet contract, not every JSON Schema keyword.
    # Upgrade to a full Draft 2020-12 validator when independent consumers need one.
    assert REQUIRED == packet.keys()
    assert packet["observed_reality"] and packet["user_value"]
    assert packet["change_type"] in {"data", "model", "software", "governance"}
    assert packet["smallest_effective_change"]
    assert isinstance(packet["deferred_abstractions"], list)
    assert packet["success_criteria"]
    assert packet["validation"]["required_checks"]
    data = packet["minimal_useful_data"]
    assert data["exists"] is True and data["source"] and data["fields"]
    fundamentals = packet["fundamentals"]
    assert FUNDAMENTALS == fundamentals.keys()
    assert all(fundamentals[key] for key in FUNDAMENTALS)


def main():
    for path in sorted((ROOT / "protocol").glob("*.yaml")):
        protocol = load(path)
        assert protocol["version"] == "0.1.0" and protocol["kind"] == "agent_protocol"

    for path in sorted((ROOT / "schemas").glob("*.json")):
        schema = load(path)
        assert schema["$schema"].endswith("draft/2020-12/schema")
        assert schema["type"] == "object"
        for ref in (value for key, value in schema.items() if key == "$ref"):
            assert (path.parent / ref.split("#", 1)[0]).is_file(), f"unresolved local ref in {path}: {ref}"
        for section in schema.get("properties", {}).values():
            if "$ref" in section:
                assert (path.parent / section["$ref"].split("#", 1)[0]).is_file(), f"unresolved local ref in {path}: {section['$ref']}"

    examples = sorted((ROOT / "examples").glob("*/decision-packet.json"))
    assert examples, "no decision packet examples found"
    for path in examples:
        packet = load(path)
        validate_packet(packet)
        assert packet["observed_reality"].startswith("Synthetic example:")

    try:
        validate_packet(load(ROOT / "tests/fixtures/invalid-decision-packet.json"))
    except (AssertionError, KeyError):
        pass
    else:
        raise AssertionError("invalid example unexpectedly passed")

    print(f"protocol checks passed ({len(examples)} synthetic examples)")


if __name__ == "__main__":
    main()
