#!/usr/bin/env python3
"""Estimate workload and Claude usage signals without fake precision."""

from __future__ import annotations

import argparse
from security_utils import read_json_safely, read_text_safely


def load_json(path: str | None) -> dict:
    return read_json_safely(path)


def read_text(path: str | None) -> str:
    return read_text_safely(path)


def band(value: int, medium: int, high: int) -> str:
    if value >= high:
        return "High"
    if value >= medium:
        return "Medium"
    return "Low"


def analyze(git_summary: dict, notes: str) -> dict:
    commits = len(git_summary.get("commits", []))
    files = len(git_summary.get("changed_files", []))
    note_words = len(notes.split())
    signal_score = commits * 2 + files + min(note_words // 100, 20)

    workload = band(signal_score, 8, 22)
    context = band(note_words + files * 40 + commits * 80, 1200, 4500)
    session_size = band(signal_score, 10, 28)

    return {
        "evidence_policy": {
            "commit_count": "actual if supplied by git summary",
            "changed_file_count": "actual if supplied by git summary",
            "session_size": "estimated",
            "context_consumption": "estimated",
            "token_consumption": "unavailable unless provided by runtime telemetry",
            "prompt_count": "estimated only when notes contain visible prompt markers",
        },
        "actual_commit_count": commits,
        "actual_changed_file_count": files,
        "estimated_session_size": session_size,
        "estimated_context_consumption": context,
        "estimated_token_consumption": "Unavailable - exact token usage was not provided.",
        "estimated_prompt_count": estimate_prompt_count(notes),
        "estimated_revision_count": estimate_revision_count(notes),
        "estimated_workload_level": workload,
        "assumptions": [
            "Commit and file counts are actual only when the git summary came from the target repository.",
            "Context and workload levels are heuristic estimates based on visible commits, files, and notes length.",
            "Exact token consumption cannot be inferred reliably from repository evidence.",
        ],
    }


def estimate_prompt_count(notes: str) -> str:
    markers = sum(notes.lower().count(marker) for marker in ["user:", "prompt:", "request:"])
    if markers:
        return f"ESTIMATED - {markers} visible prompt-like markers"
    return "ESTIMATED - unavailable; no prompt markers found"


def estimate_revision_count(notes: str) -> str:
    terms = ["revise", "again", "change", "update", "fix", "adjust", "rework"]
    count = sum(notes.lower().count(term) for term in terms)
    if count:
        return f"ESTIMATED - {count} revision-like signals"
    return "ESTIMATED - no revision signals found in supplied notes"


def markdown(result: dict) -> str:
    return "\n".join([
        "# Claude Usage And Workload Intelligence",
        "",
        f"- Actual commit count: {result['actual_commit_count']}",
        f"- Actual changed file count: {result['actual_changed_file_count']}",
        f"- Estimated session size: ESTIMATED - {result['estimated_session_size']}",
        f"- Estimated context consumption: ESTIMATED - {result['estimated_context_consumption']}",
        f"- Estimated token consumption: ESTIMATED - {result['estimated_token_consumption']}",
        f"- Estimated prompt count: {result['estimated_prompt_count']}",
        f"- Estimated revision count: {result['estimated_revision_count']}",
        f"- Estimated workload level: ESTIMATED - {result['estimated_workload_level']}",
        "",
        "## Assumptions",
        *[f"- {item}" for item in result["assumptions"]],
        "",
    ])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--git-summary", help="JSON output from git-summary.py.")
    parser.add_argument("--notes", help="Optional notes, prompt, or chat summary file.")
    parser.add_argument("--format", choices=["json", "markdown"], default="markdown")
    args = parser.parse_args()

    result = analyze(load_json(args.git_summary), read_text(args.notes))
    print(json.dumps(result, indent=2) if args.format == "json" else markdown(result), end="")


if __name__ == "__main__":
    main()
