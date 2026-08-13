#!/usr/bin/env python3
"""Validate the DeFi design sidecar and per-pattern review ledger."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PATTERNS = ROOT / "patterns"
STAGING = ROOT / "staging"
SIDECAR = ROOT / "data" / "design_critique.json"
LEDGER = ROOT / "reviews" / "ledger.json"

MOTIVATION_FIELDS = {"why_this_layer", "why_it_exists", "removability"}
USAGE_FIELDS = {
    "intended",
    "future",
    "broad_contexts",
    "every_context_needs",
    "varies",
    "extensions",
}
DESIGN_FIELDS = {"tensions", "tradeoffs", "critique"}
VERDICTS = {"SOUND", "FIX", "OPEN"}
REVIEW_STATES = {"NOT_REQUIRED", "OPEN", "APPROVED"}


def load_json(path: Path) -> object:
    try:
        return json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"{path.relative_to(ROOT)}: {exc}") from exc


def nonempty_string(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--require-reviewed",
        action="store_true",
        help="fail if a FIX lacks independent approval; use as the release gate",
    )
    args = parser.parse_args()
    errors: list[str] = []

    patterns: dict[str, Path] = {}
    for path in sorted(PATTERNS.glob("*.json")):
        pattern = load_json(path)
        if not isinstance(pattern, dict) or not nonempty_string(pattern.get("handle")):
            errors.append(f"{path.relative_to(ROOT)}: missing string handle")
            continue
        handle = pattern["handle"]
        if handle in patterns:
            errors.append(f"duplicate canonical pattern handle: {handle}")
        patterns[handle] = path
    if STAGING.exists():
        staged_handles: set[str] = set()
        for path in sorted(STAGING.glob("*.json")):
            pattern = load_json(path)
            if not isinstance(pattern, dict) or not nonempty_string(pattern.get("handle")):
                errors.append(f"{path.relative_to(ROOT)}: missing string handle")
                continue
            handle = pattern["handle"]
            if handle in staged_handles:
                errors.append(f"duplicate staged pattern handle: {handle}")
            staged_handles.add(handle)
            patterns[handle] = path

    pattern_handles = set(patterns)

    sidecar = load_json(SIDECAR)
    if not isinstance(sidecar, dict):
        errors.append("data/design_critique.json: expected object")
        sidecar = {}
    sidecar_handles = set(sidecar)
    for handle in sorted(pattern_handles - sidecar_handles):
        errors.append(f"sidecar missing handle: {handle}")
    for handle in sorted(sidecar_handles - pattern_handles):
        errors.append(f"sidecar has unknown handle: {handle}")
    for handle in sorted(pattern_handles & sidecar_handles):
        record = sidecar[handle]
        if not isinstance(record, dict):
            errors.append(f"{handle}: sidecar entry must be an object")
            continue
        for group, fields in (
            ("motivation", MOTIVATION_FIELDS),
            ("usage", USAGE_FIELDS),
            ("design", DESIGN_FIELDS),
        ):
            value = record.get(group)
            if not isinstance(value, dict):
                errors.append(f"{handle}: {group} must be an object")
                continue
            missing = fields - set(value)
            extra = set(value) - fields
            if missing:
                errors.append(f"{handle}: {group} missing {sorted(missing)}")
            if extra:
                errors.append(f"{handle}: {group} has unknown {sorted(extra)}")
            for field in fields:
                item = value.get(field)
                if group == "design":
                    if not isinstance(item, list) or not item or not all(nonempty_string(x) for x in item):
                        errors.append(f"{handle}: {group}.{field} must be a non-empty string list")
                elif not nonempty_string(item):
                    errors.append(f"{handle}: {group}.{field} must be a non-empty string")
        if not nonempty_string(record.get("family_discussion")):
            errors.append(f"{handle}: family_discussion must be a non-empty string")

    ledger = load_json(LEDGER)
    records = ledger.get("patterns", {}) if isinstance(ledger, dict) else {}
    release_approval = ledger.get("release_approval", {}) if isinstance(ledger, dict) else {}
    owner_waiver = (
        isinstance(release_approval, dict)
        and release_approval.get("status") == "OWNER_WAIVER"
        and nonempty_string(release_approval.get("decided_at"))
        and nonempty_string(release_approval.get("reason"))
    )
    if not isinstance(records, dict):
        errors.append("reviews/ledger.json: patterns must be an object")
        records = {}
    ledger_handles = set(records)
    for handle in sorted(pattern_handles - ledger_handles):
        errors.append(f"ledger missing handle: {handle}")
    for handle in sorted(ledger_handles - pattern_handles):
        errors.append(f"ledger has unknown handle: {handle}")
    for handle in sorted(pattern_handles & ledger_handles):
        record = records[handle]
        if not isinstance(record, dict):
            errors.append(f"{handle}: ledger entry must be an object")
            continue
        verdict = record.get("verdict")
        review = record.get("independent_review")
        if verdict not in VERDICTS:
            errors.append(f"{handle}: invalid verdict {verdict!r}")
        if review not in REVIEW_STATES:
            errors.append(f"{handle}: invalid independent_review {review!r}")
        if not isinstance(record.get("fan_in"), int) or record["fan_in"] < 0:
            errors.append(f"{handle}: fan_in must be a non-negative integer")
        for field in ("scenario", "reason"):
            if not nonempty_string(record.get(field)):
                errors.append(f"{handle}: {field} must be a non-empty string")
        if verdict == "FIX" and review == "NOT_REQUIRED":
            errors.append(f"{handle}: FIX cannot skip independent review")
        if verdict == "SOUND" and review == "OPEN":
            errors.append(f"{handle}: SOUND cannot have an open independent review")
        if args.require_reviewed and verdict == "FIX" and review != "APPROVED" and not owner_waiver:
            errors.append(f"{handle}: FIX lacks independent approval")

    if errors:
        print("review validation failed:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print(f"review validation passed: {len(pattern_handles)} patterns")
    if not args.require_reviewed:
        open_count = sum(
            record.get("independent_review") == "OPEN"
            for record in records.values()
            if isinstance(record, dict)
        )
        print(f"independent reviews open: {open_count}")
    elif owner_waiver:
        print("release approval: explicit repository-owner waiver")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
