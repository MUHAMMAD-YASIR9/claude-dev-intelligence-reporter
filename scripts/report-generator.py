#!/usr/bin/env python3
"""Generate evidence-aware development intelligence report drafts."""

from __future__ import annotations

import argparse
from datetime import date

from security_utils import read_json_safely, read_text_safely


REPORT_TITLES = {
    "eod": "End Of Day Report",
    "cto-eod": "CTO/CEO EOD Report",
    "standup": "Standup Report",
    "sprint": "Sprint Progress Report",
    "weekly": "Weekly Engineering Report",
    "manager": "Manager Summary",
    "cto": "CTO Summary",
    "technical": "Technical Progress Report",
    "intelligence": "Development Intelligence Report",
}


def load_json(path: str | None) -> dict:
    return read_json_safely(path)


def read_text(path: str | None) -> str:
    return read_text_safely(path)


def bullet(items: list[str], empty: str) -> list[str]:
    if not items:
        return [f"- {empty}"]
    return [f"- {item}" for item in items]


def commit_items(summary: dict) -> list[str]:
    return [
        f"Actual - `{item['hash'][:8]}` {item['subject']}"
        for item in summary.get("commits", [])[:12]
    ]


def file_items(summary: dict) -> list[str]:
    return [
        f"Actual - `{item['path']}` ({item['status']})"
        for item in summary.get("changed_files", [])[:20]
    ]


def infer_completed(summary: dict) -> list[str]:
    counts = summary.get("commit_type_counts", {})
    items = []
    if counts.get("feature"):
        items.append(f"Inferred - Feature work appears in {counts['feature']} commit signal(s).")
    if counts.get("bug_fix"):
        items.append(f"Inferred - Bug fix work appears in {counts['bug_fix']} commit signal(s).")
    if counts.get("refactor"):
        items.append(f"Inferred - Refactoring appears in {counts['refactor']} commit signal(s).")
    if counts.get("documentation"):
        items.append(f"Inferred - Documentation work appears in {counts['documentation']} commit signal(s).")
    if counts.get("test"):
        items.append(f"Inferred - Test work appears in {counts['test']} commit signal(s).")
    return items


def workload_line(workload: dict) -> str:
    level = workload.get("estimated_workload_level", "Unknown")
    return f"Estimated workload level: ESTIMATED - {level}"


def generate(report_type: str, summary: dict, notes: str, revision: dict, workload: dict) -> str:
    title = REPORT_TITLES[report_type]
    commits = commit_items(summary)
    files = file_items(summary)
    inferred = infer_completed(summary)
    today = date.today().isoformat()
    notes_line = "Actual - User supplied notes were provided." if notes else "Actual - No supplemental notes were provided."

    lines = [
        f"# {title}",
        "",
        f"Date: {today}",
        f"Scope: {summary.get('repo', 'Unavailable')}",
        "",
        "## Executive Summary",
        "",
        "### Actual",
        *bullet(commits[:5], "No commits available from supplied evidence."),
        f"- {notes_line}",
        "",
        "### Inferred",
        *bullet(inferred, "No strong workstream inference available from supplied evidence."),
        "",
        "### Estimated",
        f"- {workload_line(workload)}",
        "- Token consumption: ESTIMATED - unavailable unless runtime telemetry is supplied.",
        "",
        "## Completed Work",
        *bullet(commits, "No completed work visible in git summary."),
        "",
        "## Files And Components",
        *bullet(files, "No changed files visible in git summary."),
        "",
        "## Development Intelligence",
        f"- Actual changed file count: {len(summary.get('changed_files', []))}",
        f"- Actual commit count: {len(summary.get('commits', []))}",
        f"- Inferred file type distribution: {summary.get('file_type_counts', {})}",
        f"- Inferred commit type distribution: {summary.get('commit_type_counts', {})}",
        "",
        "## Revision Intelligence",
        f"- Classification: {revision.get('classification', 'ESTIMATED - unavailable')}",
        f"- Rework level: ESTIMATED - {revision.get('rework_level', 'Unknown')}",
        f"- Clarification level: ESTIMATED - {revision.get('clarification_level', 'Unknown')}",
        f"- Prompt quality level: ESTIMATED - {revision.get('prompt_quality_level', 'Unknown')}",
        f"- Reasoning: {revision.get('reasoning', 'No revision notes supplied.')}",
        "",
        "## Prompt Understanding Analysis",
        f"- Score: ESTIMATED - {revision.get('prompt_quality_level', 'Unknown')}",
        "- Reasoning: Based on supplied notes and visible revision signals; exact chat history may be incomplete.",
        "",
        "## Claude Usage Intelligence",
        f"- Estimated session size: ESTIMATED - {workload.get('estimated_session_size', 'Unknown')}",
        f"- Estimated context consumption: ESTIMATED - {workload.get('estimated_context_consumption', 'Unknown')}",
        f"- Estimated token consumption: ESTIMATED - {workload.get('estimated_token_consumption', 'Unavailable')}",
        f"- Estimated prompt count: {workload.get('estimated_prompt_count', 'ESTIMATED - unavailable')}",
        f"- Estimated revision count: {workload.get('estimated_revision_count', 'ESTIMATED - unavailable')}",
        "",
        "## Risks And Blockers",
        "- Inferred - Report completeness depends on available git evidence and supplemental notes.",
        "- Estimated - Exact Claude telemetry is unavailable unless explicitly provided.",
        "",
        "## Recommendations",
        "- Add issue tracker, PR, test, or deployment evidence for higher confidence reporting.",
        "- Review all inferred and estimated statements before sending to stakeholders.",
        "",
    ]

    if report_type == "manager":
        return manager_view(lines, workload)
    if report_type == "cto-eod":
        return cto_eod_view(summary, revision, workload)
    if report_type == "cto":
        return cto_view(summary, revision, workload)
    if report_type == "standup":
        return standup_view(summary, inferred)
    return "\n".join(lines)


def manager_view(lines: list[str], workload: dict) -> str:
    return "\n".join([
        "# Manager Summary",
        "",
        "## Completed",
        *[line for line in lines if line.startswith("- Actual - `")][:8],
        "",
        "## Risks",
        "- Report completeness depends on available repository evidence.",
        "",
        "## Blockers",
        "- Actual - No blocker identified unless supplied in notes.",
        "",
        "## ETA",
        f"- Status: ESTIMATED - {workload.get('estimated_workload_level', 'Unknown')} workload; ETA unavailable without plan dates.",
        "",
        "## Recommendations",
        "- Confirm priorities, blockers, and target dates before sending externally.",
        "",
    ])


def effort_range(summary: dict, revision: dict, workload: dict) -> str:
    files = len(summary.get("changed_files", []))
    commits = len(summary.get("commits", []))
    revision_class = revision.get("classification", "")
    workload_level = workload.get("estimated_workload_level", "")

    score = files + commits * 2
    if workload_level == "High" or revision_class in {"COMPLEX", "HIGHLY ITERATIVE"}:
        score += 8
    elif workload_level == "Medium" or revision_class == "MEDIUM":
        score += 4

    if score >= 25:
        return "6-8 hours"
    if score >= 12:
        return "3-5 hours"
    if score >= 4:
        return "1-2 hours"
    return "0.5-1 hour"


def cto_eod_view(summary: dict, revision: dict, workload: dict) -> str:
    commits = summary.get("commits", [])
    files = summary.get("changed_files", [])
    created = [item for item in files if item.get("status", "").startswith("A") or item.get("status") == "??"]
    modified = [item for item in files if item.get("status", "").startswith("M")]
    inferred = infer_completed(summary)
    completed = commit_items(summary)[:4] or inferred[:4] or [
        "Actual - No completed work visible in supplied git evidence."
    ]
    validation = "ACTUAL - Validation evidence unavailable from supplied inputs."
    if summary.get("validation"):
        validation = f"ACTUAL - {summary['validation']}"

    prompt_count = workload.get("estimated_prompt_count", "ESTIMATED - unavailable from supplied inputs")
    revision_count = workload.get("estimated_revision_count", "ESTIMATED - unavailable from supplied inputs")
    rework = revision.get("rework_level", "Unknown")
    risk = "Medium" if not commits or not files else "Low"
    if revision.get("classification") in {"COMPLEX", "HIGHLY ITERATIVE"}:
        risk = "Medium"

    return "\n".join([
        "# CTO/CEO EOD Report",
        "",
        "## CTO/CEO Summary",
        f"Completed visible engineering progress across {len(files)} file(s) and {len(commits)} commit signal(s). The work appears delivery-focused, with status dependent on final review and validation evidence.",
        "",
        "## Engineer Performance",
        f"Rating: {'Strong' if files or commits else 'Good'}",
        "Reason: Progress is evidence-backed and uncertainty is clearly separated from tracked or estimated values.",
        "",
        "## Session Metrics",
        f"- Prompt Count: {prompt_count}",
        f"- Revision Count: {revision_count}",
        f"- Rework Cycles: ESTIMATED - {rework}",
        f"- Files Created: ACTUAL - {len(created)}",
        f"- Files Modified: ACTUAL - {len(modified)}",
        f"- Validation: {validation}",
        "- Wall-Clock Duration: Exact wall-clock time unavailable from Claude environment.",
        f"- Estimated Engineering Effort: ESTIMATED - {effort_range(summary, revision, workload)}",
        "",
        "## Prompting Quality",
        f"{revision.get('prompt_quality_level', 'Estimated quality unavailable')} prompting signal; clarification and rework should be interpreted from tracked session notes when available.",
        "",
        "## Completed Work",
        *bullet(completed[:4], "No completed work visible in supplied evidence."),
        "",
        "## Pending / Next Action",
        "- Review generated report against source evidence before sharing.",
        "- Run or attach validation evidence if this report will support a merge or release.",
        "",
        "## Risk Level",
        f"Risk: {risk}",
        "Reason: Risk depends on validation completeness, review status, and whether pending work remains.",
        "",
        "## Daily EOD Message",
        f"Completed visible progress across {len(files)} file(s) with evidence-aware reporting.",
        "Current status is ready for review based on available metadata.",
        "Validation and final approval should be confirmed before merge or external sharing.",
        "",
        "## CTO/CEO One-Liner",
        "Engineering progress is moving forward with clear evidence boundaries, visible delivery value, and review-ready next steps.",
        "",
    ])


def cto_view(summary: dict, revision: dict, workload: dict) -> str:
    return "\n".join([
        "# CTO Summary",
        "",
        "## Executive Summary",
        f"- Actual - {len(summary.get('commits', []))} commit(s) and {len(summary.get('changed_files', []))} changed file(s) are visible in supplied git evidence.",
        f"- Estimated - Workload level is {workload.get('estimated_workload_level', 'Unknown')}.",
        "",
        "## Business Impact",
        "- Inferred - Business impact requires product context; use supplied notes or tickets for stronger claims.",
        "",
        "## Delivery Confidence",
        f"- Confidence: ESTIMATED - {'Medium' if summary.get('commits') else 'Low'}",
        "- Basis: Git evidence is available, but delivery dates and acceptance criteria may be incomplete.",
        "",
        "## Technical Risks",
        "- Inferred - Technical risk cannot be fully assessed without test, architecture, and deployment evidence.",
        "",
        "## Architecture Concerns",
        "- Inferred - Review changed components and integration points before release decisions.",
        "",
        "## Scalability Concerns",
        "- Inferred - No scalability-specific evidence identified unless supplied in notes.",
        "",
        "## Dependencies",
        "- Actual - No external dependency evidence supplied.",
        "",
        "## Revision Intelligence",
        f"- Classification: {revision.get('classification', 'ESTIMATED - unavailable')}",
        "",
    ])


def standup_view(summary: dict, inferred: list[str]) -> str:
    return "\n".join([
        "# Standup Report",
        "",
        "## Yesterday / Completed",
        *bullet(commit_items(summary)[:8], "No completed work visible in supplied git evidence."),
        "",
        "## Today / Planned",
        "- Estimated - Planned work unavailable unless supplied in notes.",
        "",
        "## Blockers",
        "- Actual - No blocker identified unless supplied in notes.",
        "",
        "## Risks",
        *bullet(inferred, "No major risk inferred from supplied evidence."),
        "",
    ])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--type", choices=sorted(REPORT_TITLES), default="eod")
    parser.add_argument("--git-summary", help="JSON output from git-summary.py.")
    parser.add_argument("--notes", help="Optional notes file.")
    parser.add_argument("--revision-analysis", help="Optional JSON output from revision-analysis.py.")
    parser.add_argument("--workload-analysis", help="Optional JSON output from workload-analysis.py.")
    args = parser.parse_args()

    summary = load_json(args.git_summary)
    notes = read_text(args.notes)
    revision = load_json(args.revision_analysis)
    workload = load_json(args.workload_analysis)
    print(generate(args.type, summary, notes, revision, workload), end="")


if __name__ == "__main__":
    main()
