#!/usr/bin/env python3
"""Estimate revision, rework, clarification, and prompt quality signals."""

from __future__ import annotations

import argparse
import json
import re

from security_utils import read_text_safely


REVISION_TERMS = [
    "revise", "revision", "again", "change", "update", "iterate", "rework",
    "fix", "adjust", "not quite", "instead", "actually", "clarify",
]
CLARIFICATION_TERMS = [
    "clarify", "what do you mean", "missing", "ambiguous", "unclear",
    "requirement", "scope", "confirm", "question",
]
REWORK_TERMS = ["rewrite", "redo", "replace", "rollback", "rework", "refactor", "change direction"]


def count_terms(text: str, terms: list[str]) -> int:
    lower = text.lower()
    return sum(len(re.findall(re.escape(term), lower)) for term in terms)


def level(count: int, low: int, high: int) -> str:
    if count >= high:
        return "High"
    if count >= low:
        return "Medium"
    return "Low"


def classify(revision_count: int, clarification_count: int, rework_count: int) -> str:
    score = revision_count + clarification_count * 2 + rework_count * 2
    if score >= 18 or rework_count >= 5:
        return "HIGHLY ITERATIVE"
    if score >= 10:
        return "COMPLEX"
    if score >= 4:
        return "MEDIUM"
    return "SMOOTH"


def prompt_quality(text: str, clarification_count: int, rework_count: int) -> str:
    has_specifics = sum(bool(re.search(pattern, text, re.I)) for pattern in [
        r"\bacceptance criteria\b", r"\bfile\b", r"\btest\b", r"\bdeadline\b",
        r"\bformat\b", r"\bmust\b", r"\bshould\b",
    ])
    if clarification_count <= 1 and rework_count == 0 and has_specifics >= 3:
        return "Excellent"
    if clarification_count <= 3 and rework_count <= 1:
        return "Good"
    if clarification_count <= 6 and rework_count <= 3:
        return "Average"
    return "Poor"


def analyze(text: str) -> dict:
    revision_count = count_terms(text, REVISION_TERMS)
    clarification_count = count_terms(text, CLARIFICATION_TERMS)
    rework_count = count_terms(text, REWORK_TERMS)
    classification = classify(revision_count, clarification_count, rework_count)
    quality = prompt_quality(text, clarification_count, rework_count)

    return {
        "evidence_policy": {
            "term_counts": "estimated from supplied notes",
            "classification": "estimated heuristic",
            "prompt_quality": "estimated heuristic",
        },
        "estimated_revision_signal_count": revision_count,
        "estimated_clarification_signal_count": clarification_count,
        "estimated_rework_signal_count": rework_count,
        "rework_level": level(rework_count, 2, 5),
        "clarification_level": level(clarification_count, 3, 7),
        "classification": classification,
        "prompt_quality_level": quality,
        "reasoning": (
            f"ESTIMATED from supplied text: {revision_count} revision signals, "
            f"{clarification_count} clarification signals, and {rework_count} rework signals."
        ),
    }


def markdown(result: dict) -> str:
    return "\n".join([
        "# Revision Intelligence",
        "",
        f"- Classification: {result['classification']}",
        f"- Rework level: ESTIMATED - {result['rework_level']}",
        f"- Clarification level: ESTIMATED - {result['clarification_level']}",
        f"- Prompt quality level: ESTIMATED - {result['prompt_quality_level']}",
        f"- Reasoning: {result['reasoning']}",
        "",
    ])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="Notes, prompt, or chat summary file.")
    parser.add_argument("--format", choices=["json", "markdown"], default="markdown")
    args = parser.parse_args()

    text = read_text_safely(args.input)
    result = analyze(text)
    print(json.dumps(result, indent=2) if args.format == "json" else markdown(result), end="")


if __name__ == "__main__":
    main()
