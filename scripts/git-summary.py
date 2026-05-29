#!/usr/bin/env python3
"""Summarize git activity for development intelligence reports."""

from __future__ import annotations

import argparse
import json
import subprocess
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from security_utils import filter_safe_paths, redact_secrets


def run_git(args: list[str], cwd: Path) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def commit_args(args: argparse.Namespace) -> list[str]:
    git_args = ["log", "--pretty=format:%H%x09%an%x09%ad%x09%s", "--date=iso-strict"]
    if args.since:
        git_args.extend(["--since", args.since])
    if args.until:
        git_args.extend(["--until", args.until])
    if args.author:
        git_args.extend(["--author", args.author])
    if args.range:
        git_args.append(args.range)
    return git_args


def parse_commits(raw: str) -> list[dict[str, str]]:
    commits = []
    for line in raw.splitlines():
        parts = line.split("\t", 3)
        if len(parts) == 4:
            commits.append({
                "hash": parts[0],
                "author": parts[1],
                "date": parts[2],
                "subject": redact_secrets(parts[3]),
            })
    return commits


def git_log(cwd: Path, args: argparse.Namespace) -> str:
    result = subprocess.run(
        ["git", *commit_args(args)],
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0 and "does not have any commits yet" in result.stderr:
        return ""
    if result.returncode != 0:
        raise SystemExit(f"git {' '.join(commit_args(args))} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def changed_files(cwd: Path, args: argparse.Namespace) -> list[dict[str, str]]:
    has_head = subprocess.run(
        ["git", "rev-parse", "--verify", "HEAD"],
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    ).returncode == 0
    if not has_head and not args.range:
        raw_status = run_git(["status", "--porcelain", "-uall"], cwd)
        files = []
        for line in raw_status.splitlines():
            if len(line) > 3:
                files.append({"status": line[:2].strip() or "?", "path": line[3:]})
        return filter_safe_paths(files)

    git_args = ["diff", "--name-status"]
    if args.range:
        git_args.append(args.range)
    elif args.since or args.until or args.author:
        commits = parse_commits(git_log(cwd, args))
        if not commits:
            return []
        oldest = commits[-1]["hash"]
        newest = commits[0]["hash"]
        git_args.append(f"{oldest}^..{newest}")
    else:
        git_args.append("HEAD")
    raw = run_git(git_args, cwd)
    files = []
    for line in raw.splitlines():
        parts = line.split("\t")
        if len(parts) >= 2:
            files.append({"status": parts[0], "path": parts[-1]})
    return filter_safe_paths(files)


def classify_file(path: str) -> str:
    lower = path.lower()
    if lower.endswith((".md", ".rst", ".txt")):
        return "documentation"
    if "test" in lower or lower.endswith((".spec.ts", ".test.ts", ".spec.js", ".test.js")):
        return "test"
    if lower.endswith((".py", ".ts", ".tsx", ".js", ".jsx", ".go", ".rs", ".java", ".cs")):
        return "source"
    if lower.endswith((".yml", ".yaml", ".json", ".toml", ".ini", ".env.example")):
        return "configuration"
    return "other"


def infer_commit_type(subject: str) -> str:
    text = subject.lower()
    if any(word in text for word in ["fix", "bug", "defect", "hotfix"]):
        return "bug_fix"
    if any(word in text for word in ["feat", "feature", "add", "implement"]):
        return "feature"
    if any(word in text for word in ["refactor", "cleanup", "clean up"]):
        return "refactor"
    if any(word in text for word in ["test", "spec", "coverage"]):
        return "test"
    if any(word in text for word in ["doc", "readme", "docs"]):
        return "documentation"
    return "other"


def build_summary(args: argparse.Namespace) -> dict:
    cwd = Path(args.repo).resolve()
    commits = parse_commits(git_log(cwd, args))
    files = changed_files(cwd, args)
    file_type_counts = Counter(classify_file(item["path"]) for item in files)
    commit_type_counts = Counter(infer_commit_type(item["subject"]) for item in commits)

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "repo": str(cwd),
        "range": args.range or "working criteria",
        "filters": {"since": args.since, "until": args.until, "author": args.author},
        "evidence_policy": {
            "commit_count": "actual",
            "changed_files": "actual",
            "file_type_counts": "inferred from file paths",
            "commit_type_counts": "inferred from commit subjects",
        },
        "commits": commits,
        "changed_files": files,
        "file_type_counts": dict(file_type_counts),
        "commit_type_counts": dict(commit_type_counts),
    }


def markdown(summary: dict) -> str:
    lines = [
        "# Git Activity Summary",
        "",
        f"- Repo: `{summary['repo']}`",
        f"- Generated at: `{summary['generated_at']}`",
        f"- Commit count: Actual - {len(summary['commits'])}",
        f"- Changed files: Actual - {len(summary['changed_files'])}",
        "",
        "## Commit Type Signals",
    ]
    for key, value in sorted(summary["commit_type_counts"].items()):
        lines.append(f"- {key}: Inferred - {value}")
    lines.extend(["", "## File Type Signals"])
    for key, value in sorted(summary["file_type_counts"].items()):
        lines.append(f"- {key}: Inferred - {value}")
    lines.extend(["", "## Commits"])
    for item in summary["commits"]:
        lines.append(f"- `{item['hash'][:8]}` {item['subject']} ({item['author']}, {item['date']})")
    lines.extend(["", "## Changed Files"])
    for item in summary["changed_files"]:
        lines.append(f"- {item['status']} `{item['path']}`")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=".", help="Repository path.")
    parser.add_argument("--range", help="Git revision range, for example v1.0.0..HEAD.")
    parser.add_argument("--since", help="Git --since value, for example yesterday or 2026-05-01.")
    parser.add_argument("--until", help="Git --until value.")
    parser.add_argument("--author", help="Filter commits by author.")
    parser.add_argument("--format", choices=["json", "markdown"], default="json")
    args = parser.parse_args()

    summary = build_summary(args)
    if args.format == "markdown":
        print(markdown(summary), end="")
    else:
        print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
