# Architecture

Claude Dev Intelligence Reporter is organized around four layers: skill instructions, security utilities, deterministic helpers, and audience-specific report formats.

## Layers

### 1. Skill Entrypoint

`SKILL.md` defines when Claude should use the skill and how to reason about evidence. It stays concise so it can be loaded into context without crowding out the user's repository.

### 2. Security Utilities

`scripts/security_utils.py` provides shared path filtering and redaction behavior. It excludes common secret paths and redacts common sensitive values before notes are analyzed.

The security utility layer is intentionally local-only, standard-library only, readable, and free of network calls.

### 3. Evidence Helpers

The `scripts/` directory provides standard-library Python helpers:

- `security_utils.py`: filters sensitive paths and redacts common secrets.
- `redact-secrets.py`: redacts local notes or standard input.
- `safe-analysis-example.py`: demonstrates safe metadata and excluded paths.
- `git-summary.py`: extracts commits, changed files, and inferred workstream signals.
- `revision-analysis.py`: estimates iteration, clarification, rework, and prompt quality signals from notes.
- `workload-analysis.py`: estimates workload and Claude usage signals without claiming exact telemetry.
- `report-generator.py`: drafts audience-aware reports from evidence.
- `release-generator.py`: drafts release notes from commit summaries.
- `demo-script-generator.py`: creates demo walkthrough scripts.

### 4. Output Templates

The `templates/` directory contains report structures for each audience and use case. Templates enforce consistent sections and evidence labels.

## Evidence Integrity

The system uses three evidence classes:

- `Actual`: directly observed in git, files, tests, notes, or user input.
- `Inferred`: reasonable interpretation from actual evidence.
- `Estimated`: approximate signal derived from incomplete evidence.

This is the core architectural constraint. The skill should be useful without becoming overconfident.

## Data Flow

```text
safe local metadata / redacted notes / ticket names / PR titles
        |
        v
secret filtering and redaction helpers
        |
        v
git-summary.py + analysis scripts
        |
        v
structured evidence and estimates
        |
        v
template-guided Claude report
        |
        v
stakeholder-ready output
```

## Extension Points

- Issue tracker adapters can add actual ticket status and acceptance criteria.
- Pull request adapters can add review, approval, and merge confidence signals.
- CI adapters can add actual validation evidence.
- Organization style profiles can tune tone, section names, and risk thresholds.

## Non-Goals

- Replacing engineering judgment.
- Inventing exact productivity or token metrics.
- Ranking developers.
- Producing surveillance-style analytics.
- Uploading repository contents.
- Collecting telemetry or analytics.
- Providing compliance approval or legal advice.
