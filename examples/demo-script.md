# Demo Video Script

Feature: Claude Dev Intelligence Reporter
Audience: Engineering leaders and developers
Duration: ESTIMATED - 4 to 6 minutes

## Introduction

"In this walkthrough, we will show how Claude Dev Intelligence Reporter turns development activity into professional, evidence-aware engineering updates."

## Feature Overview

"The skill generates end-of-day reports, standup updates, weekly summaries, release notes, manager updates, CTO summaries, and demo scripts. It is designed to behave like a development analyst, not a generic status generator."

## User Flow

1. Open a development repository with git history.
2. Ask Claude to use the skill to generate a weekly engineering report.
3. Claude gathers git evidence and optionally reads notes or ticket context.
4. Claude produces a report that separates actual facts, inferred impact, and estimated workload.
5. Review the risk, validation, and recommendation sections.

## Technical Highlights

- Python helper scripts summarize git evidence and estimate workload signals.
- Templates keep report structure consistent by audience.
- The skill explicitly prevents fake precision around token counts and session metrics.

## Validation Steps

- Run `python scripts/git-summary.py --format markdown`.
- Run `python scripts/report-generator.py --type weekly`.
- Compare report claims against the underlying git evidence.

## Business Value

- Reduces manual status reporting time.
- Improves leadership visibility.
- Makes engineering progress easier to communicate without losing nuance.

## Closing Summary

"Claude Dev Intelligence Reporter helps teams communicate software delivery with clarity, evidence, and appropriate confidence."

## Evidence Notes

- Actual: Demo flow is based on repository scripts and templates.
- Inferred: The workflow should reduce reporting friction for teams already using Claude.
- Estimated: Duration is estimated because narration speed and demo depth vary.
