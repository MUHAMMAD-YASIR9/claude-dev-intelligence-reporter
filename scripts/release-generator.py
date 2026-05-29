#!/usr/bin/env python3
"""Generate evidence-aware release notes from git summary JSON."""

from __future__ import annotations

import argparse
from datetime import date

from security_utils import read_json_safely


CATEGORIES = {
    "feature": "Feature",
    "bug_fix": "Bug Fix",
    "refactor": "Technical Improvement",
    "test": "Technical Improvement",
    "documentation": "Enhancement",
    "other": "Enhancement",
}


def load_summary(path: str | None) -> dict:
    return read_json_safely(path)


def infer_type(subject: str) -> str:
    text = subject.lower()
    if any(word in text for word in ["fix", "bug", "defect", "hotfix"]):
        return "bug_fix"
    if any(word in text for word in ["feat", "feature", "add", "implement"]):
        return "feature"
    if "security" in text or "auth" in text or "permission" in text:
        return "security"
    if any(word in text for word in ["refactor", "test", "coverage", "ci", "build"]):
        return "refactor"
    if any(word in text for word in ["doc", "readme"]):
        return "documentation"
    return "other"


def generate(summary: dict, release: str) -> str:
    buckets = {
        "Feature": [],
        "Enhancement": [],
        "Bug Fix": [],
        "Technical Improvement": [],
        "Security Improvement": [],
    }
    for commit in summary.get("commits", []):
        kind = infer_type(commit["subject"])
        category = "Security Improvement" if kind == "security" else CATEGORIES.get(kind, "Enhancement")
        buckets[category].append(f"- Actual - {commit['subject']} (`{commit['hash'][:8]}`)")

    lines = [
        "# Release Notes",
        "",
        f"Release: {release}",
        f"Date: {date.today().isoformat()}",
        f"Scope: {summary.get('range', 'Unavailable')}",
        "",
    ]
    for category, items in buckets.items():
        lines.append(f"## {category}")
        lines.append("")
        if items:
            lines.extend(items)
        elif category == "Security Improvement":
            lines.append("- Actual - No security-specific changes identified from available evidence.")
        else:
            lines.append("- Actual - No changes identified from available evidence.")
        lines.append("")

    lines.extend([
        "## Migration Notes",
        "",
        "- Inferred - No migration requirement identified from commit subjects. Review diffs and deployment notes before release.",
        "",
        "## Validation",
        "",
        "- Estimated - Validation evidence unavailable unless supplied separately.",
        "",
        "## Evidence Notes",
        "",
        f"- Actual: {len(summary.get('commits', []))} commit(s) in supplied summary.",
        "- Inferred: Categories are inferred from commit subjects.",
        "- Estimated: Release risk and validation completeness require additional CI, test, and deployment evidence.",
        "",
    ])
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--git-summary", help="JSON output from git-summary.py.")
    parser.add_argument("--release", default="Unreleased")
    args = parser.parse_args()
    print(generate(load_summary(args.git_summary), args.release), end="")


if __name__ == "__main__":
    main()
