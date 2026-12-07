"""Validate CSV model exports and emit machine-readable JSON findings."""
import argparse
import csv
import json
from pathlib import Path


def audit(stream):
    fields = ("element_id", "category", "level", "asset_tag")
    reader = csv.DictReader(stream, strict=True)
    header = reader.fieldnames or []
    if set(fields) - set(header) or len(header) != len(set(header)):
        raise ValueError("Expected unique columns including " + ", ".join(fields))
    ids, tags, findings = {}, {}, []
    for row in reader:
        line = reader.line_num
        if None in row:
            raise ValueError(f"Extra CSV columns on line {line}")
        values = {key: (row[key] or "").strip() for key in fields}
        def report(rule, field, **details):
            findings.append(dict(line=line, rule=rule, field=field, **details))
        for key, value in values.items():
            if not value:
                report("missing_parameter", key)
        element = values["element_id"]
        if element:
            if element in ids:
                report("duplicate_element_id", "element_id", first_line=ids[element])
            ids.setdefault(element, line)
        tag = values["asset_tag"].casefold()
        if tag and element:
            if tag in tags and tags[tag][0] != element:
                report("tag_assigned_to_multiple_elements", "asset_tag", first_line=tags[tag][1])
            tags.setdefault(tag, (element, line))
    return findings


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    try:
        with args.csv.open(encoding="utf-8-sig", newline="") as stream:
            findings = audit(stream)
    except (ValueError, OSError, csv.Error) as error:
        parser.exit(2, f"Invalid export: {error}\n")
    print(json.dumps(findings, indent=2))
    raise SystemExit(int(bool(findings)))
