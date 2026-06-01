from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path


REQUIRED_FIELDS = {
    "control_id",
    "clause_ref",
    "category",
    "rule",
    "threshold",
    "severity",
    "system_field",
    "evidence",
}

VALID_SEVERITIES = {"low", "medium", "high", "critical"}


def load_controls(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list):
        raise ValueError("top-level JSON value must be a list")
    return data


def validate_controls(controls: list[dict]) -> list[str]:
    errors: list[str] = []
    seen_ids: set[str] = set()

    for index, item in enumerate(controls, start=1):
        if not isinstance(item, dict):
            errors.append(f"item {index}: must be an object")
            continue

        missing = sorted(REQUIRED_FIELDS - item.keys())
        if missing:
            errors.append(f"item {index}: missing fields: {', '.join(missing)}")

        control_id = item.get("control_id")
        if control_id in seen_ids:
            errors.append(f"item {index}: duplicate control_id: {control_id}")
        elif isinstance(control_id, str):
            seen_ids.add(control_id)

        severity = item.get("severity")
        if severity not in VALID_SEVERITIES:
            errors.append(
                f"item {index}: severity must be one of {', '.join(sorted(VALID_SEVERITIES))}"
            )

        threshold = item.get("threshold")
        if threshold is not None and not isinstance(threshold, dict):
            errors.append(f"item {index}: threshold must be an object or null")

    return errors


def build_report(controls: list[dict]) -> str:
    grouped: dict[str, list[dict]] = defaultdict(list)
    for item in controls:
        grouped[str(item.get("category", "other"))].append(item)

    lines = ["# Risk-Control Mapping Report", ""]
    lines.append(f"Total controls: {len(controls)}")
    lines.append("")

    for category in sorted(grouped):
        lines.append(f"## {category.title()}")
        lines.append("")
        for item in sorted(grouped[category], key=lambda value: value["control_id"]):
            lines.append(f"### {item['control_id']} ({item['severity']})")
            lines.append("")
            lines.append(f"- Clause: `{item['clause_ref']}`")
            lines.append(f"- Rule: {item['rule']}")
            lines.append(f"- System field: `{item['system_field']}`")
            lines.append(f"- Threshold: `{json.dumps(item['threshold'], ensure_ascii=False)}`")
            lines.append(f"- Evidence: {item['evidence']}")
            lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="riskmapper")
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser("validate", help="validate a controls JSON file")
    validate_parser.add_argument("path", type=Path)

    report_parser = subparsers.add_parser("report", help="generate a Markdown report")
    report_parser.add_argument("path", type=Path)

    args = parser.parse_args(argv)

    try:
        controls = load_controls(args.path)
        errors = validate_controls(controls)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.command == "validate":
        if errors:
            for error in errors:
                print(f"error: {error}", file=sys.stderr)
            return 1
        print(f"ok: {len(controls)} controls validated")
        return 0

    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 1

    print(build_report(controls))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
