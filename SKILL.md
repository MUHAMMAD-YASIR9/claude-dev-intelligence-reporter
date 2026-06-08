---
name: claude-dev-intelligence-reporter
description: Generate security-aware, privacy-first development intelligence reports from local software delivery activity. Use when Claude needs to create concise CTO/CEO-ready EOD reports, end-of-day reports, standup updates, sprint or weekly engineering reports, release notes, demo scripts, manager summaries, CTO summaries, or technical progress reports from safe development metadata such as git commit titles, branch names, file names, PR titles, ticket names, user-provided notes, and Claude's own session activity. Especially useful when reports must avoid source code leakage, redact secrets, distinguish actual facts from tracked session facts, inferred insights, and estimated metrics, and remain suitable for enterprise, SOC 2, PCI DSS, HIPAA-aware, ISO 27001, financial, government contractor, or regulated environments.
---

# Claude Dev Intelligence Reporter

Use this skill to turn development activity into clear engineering intelligence. Produce reports that read like a strong engineering manager, technical lead, product manager, scrum master, release manager, and development analyst collaborated on the update.

## Security And Privacy Rules

- Privacy First.
- No Telemetry.
- No Tracking.
- No Analytics Collection.
- No Remote Uploads.
- Local Analysis Only.
- User Controlled.
- User Responsible For Compliance Validation.
- Do not upload source code automatically.
- Do not send repository contents externally.
- Do not add telemetry, tracking, analytics collection, or hidden network calls.
- Do not intentionally read secrets, production credentials, private keys, certificates, customer data, personal data, financial data, payment card data, or health data.
- Prefer safe metadata: git commit titles, PR titles, branch names, file names, ticket names, and user-provided redacted notes.
- Avoid full source code analysis by default.
- Use `scripts/redact-secrets.py` or `scripts/security_utils.py` when notes may contain sensitive values.
- Treat generated reports as advisory and user-validated, not legal, compliance, audit, or regulatory evidence.

## Operating Principles

- Separate every important claim into `Actual`, `Inferred`, or `Estimated`.
- For session activity Claude directly observed in the current conversation, label counts and actions as `TRACKED`.
- Never invent exact counts, token usage, session size, prompt count, or revision count. Mark uncertain values as `ESTIMATED` and state the assumption.
- Prefer local evidence: git commits, diffs, file paths, test output, issue text, user notes, and chat summaries.
- Be explicit about missing data and confidence level.
- Keep management summaries concise; keep intelligence reports more analytical.
- Surface risks, blockers, dependencies, technical debt, and next actions.
- Preserve human review expectations for every externally shared report.

## Live Session Tracking

Maintain a lightweight internal session log during the work whenever this skill is active. Use it to generate final EOD reports wherever possible.

Track:

- Prompt count:
  - Total prompts
  - Clarification prompts
  - Correction/revision prompts
  - Implementation prompts
  - Review/testing prompts
- Revision count:
  - Requirement clarification
  - Actual rework
  - Bug fix after implementation
  - Design adjustment
  - Scope change
- Work timing:
  - Session start time when the first implementation-related prompt is received, if available.
  - Session end time when the final report is generated, if available.
  - Wall-clock duration only when timestamps are available.
- Claude work summary:
  - Files read
  - Files created
  - Files modified
  - Commands run
  - Tests/type checks run
  - Errors fixed
  - Blockers found
  - Pending validation

If exact wall-clock time is unavailable, say: `Exact wall-clock time unavailable from Claude environment.` Then provide `Estimated Engineering Effort: X-Y hours`.

Estimate engineering effort from files created/modified, implementation complexity, refactoring, validation/testing, prompt count, revision count, errors fixed, and pending validation. Always label this as `Estimated Engineering Effort`; never present it as exact tracked hours.

## Evidence Model

Classify evidence before writing:

- `Actual`: Directly visible in provided artifacts, repository state, command output, commits, diffs, or user-supplied facts.
- `Tracked`: Directly observed by Claude during the current active session, such as prompts received, files edited, commands run, validations attempted, and blockers encountered.
- `Inferred`: Reasonable conclusion from actual evidence, such as likely component ownership or feature intent from changed files.
- `Estimated`: Approximation from incomplete evidence, such as workload level, context consumption, or revision count.

If a report includes metrics, use this format:

```markdown
- Value: ESTIMATED - Medium workload
- Basis: 9 modified files, 4 feature-oriented commits, and test updates visible in git history.
- Confidence: Medium
```

## Recommended Workflow

1. Gather available evidence:
   - Run `scripts/git-summary.py` when a git repository is available.
   - Use user-provided redacted notes, tickets, prompts, or chat summaries when available.
   - Do not read secret files or sensitive production configuration.
   - Read relevant templates only for the requested output type.
2. Analyze work:
   - Completed, in-progress, and planned work.
   - Files modified, components created, APIs integrated, bugs fixed, refactors, technical debt, architecture decisions.
3. Analyze iteration quality:
   - Use `scripts/revision-analysis.py` for prompt/revision signals when notes are available.
   - Classify as `SMOOTH`, `MEDIUM`, `COMPLEX`, or `HIGHLY ITERATIVE`.
4. Analyze Claude usage:
   - Use `scripts/workload-analysis.py` for estimated workload and context signals.
   - Mark all unavailable exact data as `ESTIMATED`.
5. Generate the requested report:
   - Use `scripts/report-generator.py` for structured report drafts.
   - Use `scripts/release-generator.py` for release notes.
   - Use `scripts/demo-script-generator.py` for demo walkthrough scripts.
   - For a short executive EOD, use the CTO/CEO EOD format and keep the report concise.
6. Polish for audience:
   - Manager: concise status, risks, blockers, ETA, recommendations.
   - CTO/CEO EOD: delivery, productivity, quality, risks, and next action only.
   - CTO: business impact, confidence, architecture, scalability, dependencies.
   - Engineering: evidence, decisions, validation, tradeoffs, next steps.

## Report Types

Use these templates as formatting anchors:

- End of day: `templates/eod-template.md`
- CTO/CEO EOD: `templates/cto-eod-template.md`
- Standup: `templates/standup-template.md`
- Weekly engineering: `templates/weekly-template.md`
- Sprint progress: `templates/sprint-template.md`
- Release notes: `templates/release-template.md`
- Manager summary: `templates/manager-template.md`
- CTO summary: `templates/cto-template.md`
- Technical progress: `templates/technical-template.md`
- Demo script: `templates/demo-template.md`

## Revision Intelligence

Estimate iteration quality from visible evidence:

- `SMOOTH`: Clear requirements, few revisions, low rework, direct implementation path.
- `MEDIUM`: Some clarification or moderate changes, but stable direction.
- `COMPLEX`: Multiple revisions, meaningful rework, ambiguous or changing requirements.
- `HIGHLY ITERATIVE`: Many revisions, significant rework, shifting scope, or repeated clarification loops.

Always include reasoning:

```markdown
Classification: COMPLEX
Reasoning: Actual evidence shows repeated edits across the same feature area and multiple validation fixes. Inferred cause is evolving requirements. Revision count is ESTIMATED because full chat history is unavailable.
```

## Prompt Understanding Analysis

Score prompt quality as `Excellent`, `Good`, `Average`, or `Poor`.

Consider:

- Prompt clarity
- Requirement completeness
- Ambiguity level
- Missing requirements
- Requirement changes
- Delivery risk

Do not blame the requester. Explain how clarity affected implementation confidence and revision load.

## Output Quality Bar

For CTO/CEO EOD reports, generate only these sections unless the user asks for a detailed audit report:

1. `CTO/CEO Summary`: 2-3 lines maximum.
2. `Engineer Performance`: rating plus 1-2 line reason.
3. `Session Metrics`: prompt count, revision count, rework cycles, files created, files modified, validation, wall-clock duration, estimated engineering effort.
4. `Prompting Quality`: 1-2 lines.
5. `Completed Work`: maximum 4 bullets.
6. `Pending / Next Action`: maximum 3 bullets.
7. `Risk Level`: low, medium, or high with 1-line reason.
8. `Daily EOD Message`: 3-5 lines, ready for ClickUp, Slack, Jira, or email.
9. `CTO/CEO One-Liner`: one strong executive line.

Do not include token/context usage unless specifically requested. Do not include unnecessary technical file-by-file details. Keep the final output short, precise, and executive-friendly.

Every report should include:

- Clear title and date/time context when known.
- Audience-appropriate summary.
- Evidence-aware sections using `Actual`, `Inferred`, and `Estimated`.
- Risks and blockers when relevant.
- Validation status and test evidence when available.
- Next actions and recommendations.

Avoid:

- Fake precision.
- Unsupported claims about tokens or productivity.
- Compliance approval claims.
- Legal conclusions.
- Secret values or sensitive source snippets.
- Generic status filler.
- Marketing tone for engineering reports.

## Compliance Disclaimer

This skill is an AI-assisted reporting utility. Outputs may contain inferred or estimated information. Users are responsible for validating generated outputs before sharing externally and for ensuring compliance with organizational policies, laws, contracts, and regulatory obligations.
