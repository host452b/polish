"""Check a security control report locally without reading any referenced records."""

import argparse
import json
from pathlib import Path


def require_text(record, field, location):
    value = record.get(field)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{location}.{field} requires nonempty text")
    return value.strip()


def validate(report):
    if not isinstance(report, dict):
        raise ValueError("Use a JSON object for the report")
    require_text(report, "scope", "report")
    claims = report.get("claims")
    if not isinstance(claims, list) or not claims:
        raise ValueError("Provide at least one claim in the claims array")

    seen = set()
    for index, item in enumerate(claims):
        location = f"claims[{index}]"
        if not isinstance(item, dict):
            raise ValueError(f"{location} requires an object")
        key = require_text(item, "id", location)
        if key in seen:
            raise ValueError(f"{location}.id duplicates an earlier ID")
        seen.add(key)
        for field in ("claim", "reason", "next_action"):
            require_text(item, field, location)
        status = item.get("status")
        if status not in ("supported", "contradicted", "unknown", "out_of_scope"):
            raise ValueError(f"{location}.status has an unknown value")
        refs = item.get("evidence")
        if not isinstance(refs, list) or not all(isinstance(r, str) and r.strip() for r in refs):
            raise ValueError(f"{location}.evidence requires an array of nonempty text locators")
        if status in ("supported", "contradicted") and not refs:
            raise ValueError(f"{location}.evidence requires a source for this status")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    try:
        validate(json.loads(args.report.read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print("Report format valid. Check the evidence separately.")


if __name__ == "__main__":
    main()
