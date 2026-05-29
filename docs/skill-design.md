# Skill Design

This skill follows progressive disclosure principles.

## Discovery

The `description` in `SKILL.md` includes the important trigger language:

- end-of-day reports
- standup updates
- sprint and weekly reports
- release notes
- demo scripts
- manager summaries
- CTO summaries
- technical progress reports
- development intelligence reports

Claude should trigger the skill when a user asks for engineering communication derived from development activity.

## Concise Core Instructions

The skill body focuses on:

- security and privacy rules
- evidence classification
- workflow
- report types
- revision intelligence
- prompt understanding analysis
- usage intelligence constraints
- output quality bar

Templates and scripts carry the detailed mechanics.

## Why Scripts Exist

Scripts prevent Claude from repeatedly rewriting fragile logic for git parsing, heuristic counting, and report scaffolding. They also make the project usable outside a single chat session.

## Why Templates Exist

Each audience expects different density and emphasis:

- Developers need file, validation, and technical detail.
- Managers need completed work, blockers, risk, ETA, and recommendations.
- CTOs need business impact, architecture risk, scalability, dependencies, and confidence.
- Release readers need categorized changes.
- Demo viewers need a coherent walkthrough.

## Hallucination Controls

The skill explicitly requires:

- no fake exact token counts
- no invented session size
- no unsupported productivity claims
- no unqualified conclusions from git-only evidence
- explicit assumptions for estimates
- no compliance approval claims
- no legal conclusions

## Recommended Report Behavior

Good reports should say:

```text
Estimated token consumption: ESTIMATED - unavailable because runtime telemetry was not provided.
```

They should not say:

```text
Token consumption: 48,320 tokens.
```

unless the exact value is supplied by a trusted source.

## Security Controls

The skill tells Claude to prefer safe metadata and avoid sensitive inputs by default. The scripts reinforce this with:

- Sensitive path filtering.
- Redaction helpers.
- Local-only execution.
- Standard-library-only code.
- No telemetry, tracking, analytics, or remote uploads.

This does not remove the need for human review. It reduces accidental exposure risk and makes the workflow easier for security teams to audit.
