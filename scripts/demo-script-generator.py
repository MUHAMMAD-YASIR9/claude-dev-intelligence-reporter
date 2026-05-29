#!/usr/bin/env python3
"""Generate a demo walkthrough script."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

from security_utils import read_text_safely


def read_text(path: str | None) -> str:
    return read_text_safely(path)


def generate(feature: str, audience: str, notes: str, duration: str) -> str:
    notes_summary = "Supplemental notes were provided." if notes else "No supplemental notes were provided."
    return "\n".join([
        "# Demo Video Script",
        "",
        f"Feature: {feature}",
        f"Audience: {audience}",
        f"Date: {date.today().isoformat()}",
        f"Duration: ESTIMATED - {duration}",
        "",
        "## Introduction",
        "",
        f"\"Today we are walking through {feature}, focusing on what changed, how the user experiences it, and why it matters.\"",
        "",
        "## Feature Overview",
        "",
        f"- Actual - {notes_summary}",
        f"- Inferred - {feature} should be explained through user value first, then technical implementation details.",
        "",
        "## User Flow",
        "",
        "1. Start from the entry point the user naturally uses.",
        "2. Show the primary successful path.",
        "3. Highlight any important edge case or validation state.",
        "4. End on the completed outcome or business result.",
        "",
        "## Technical Highlights",
        "",
        "- Describe the key component, API, data model, integration, or architecture change.",
        "- Call out validation, performance, reliability, or security improvements when evidence is available.",
        "",
        "## Validation Steps",
        "",
        "- Show the core flow working end to end.",
        "- Mention automated tests, build checks, or manual QA only when actually performed.",
        "- If validation evidence is unavailable, say so explicitly.",
        "",
        "## Business Value",
        "",
        "- Explain the customer, operational, revenue, risk, or productivity value.",
        "- Tie the demo back to the original problem or delivery goal.",
        "",
        "## Closing Summary",
        "",
        f"\"{feature} is ready for review based on the visible implementation evidence. Remaining risks and validation gaps should be confirmed before release.\"",
        "",
        "## Evidence Notes",
        "",
        f"- Actual: {notes_summary}",
        "- Inferred: User flow and business value should be refined with product context.",
        "- Estimated: Duration and workload are estimated unless timing data is supplied.",
        "",
    ])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--feature", required=True)
    parser.add_argument("--audience", default="stakeholders")
    parser.add_argument("--duration", default="4 to 6 minutes")
    parser.add_argument("--notes", help="Optional notes file.")
    args = parser.parse_args()
    print(generate(args.feature, args.audience, read_text(args.notes), args.duration), end="")


if __name__ == "__main__":
    main()
