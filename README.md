# Claude Dev Intelligence Reporter

Claude Dev Intelligence Reporter is a security-first, privacy-first Claude Skill for generating professional development intelligence reports from local development activity.

It helps developers using Claude Code and Claude Desktop produce end-of-day reports, standup updates, sprint progress reports, weekly engineering summaries, release notes, demo scripts, manager updates, CTO summaries, and technical progress reports.

The project is evidence-aware: reports distinguish `Actual`, `Inferred`, and `Estimated` information. It does not invent exact token counts, session sizes, productivity metrics, or compliance conclusions when exact data is unavailable.

## Security First

This project is designed for enterprise review and local-only operation.

- Privacy First.
- No Telemetry.
- No Tracking.
- No Analytics Collection.
- No Remote Uploads.
- No hidden network calls.
- No automatic source code upload.
- No obfuscated code.
- Open source and auditable.
- Local Analysis Only.
- User Controlled.
- User Responsible For Compliance Validation.
- Human review required before external sharing.

Security over features. Privacy over convenience. Transparency over automation.

## Privacy First

The helper scripts operate on local inputs supplied by the user. They do not include network calls, analytics libraries, background services, or remote storage.

Prefer safe metadata:

- Git commit titles
- PR titles
- Branch names
- File names
- Ticket names
- User-provided redacted notes

Avoid by default:

- Full source code
- Secret files
- Production credentials
- Sensitive configs
- Customer data
- Personal data
- Financial data
- Payment card data
- Health data

## Compliance Disclaimer

This tool is an AI-assisted reporting utility. Outputs may contain inferred or estimated information. Users are responsible for validating generated outputs before sharing externally. Users are responsible for ensuring compliance with organizational policies.

This project has not undergone formal assessment for SOC 2, PCI DSS, HIPAA, ISO 27001, FedRAMP, or any other regulatory framework. It is intended to assist teams that need safer reporting practices; it does not provide legal advice, audit assurance, or regulatory approval.

## Enterprise Guidance

Organizations should review the repository before adoption:

- [SKILL.md](SKILL.md)
- [SECURITY.md](SECURITY.md)
- [docs/security.md](docs/security.md)
- [docs/privacy.md](docs/privacy.md)
- [docs/compliance.md](docs/compliance.md)
- [docs/threat-model.md](docs/threat-model.md)
- [docs/enterprise-usage.md](docs/enterprise-usage.md)
- [scripts/](scripts/)

Recommended GitHub controls:

- Branch protection
- Pull request approvals
- Secret scanning
- Dependabot or equivalent dependency review
- MFA for maintainers
- CODEOWNERS for sensitive paths
- Signed commits where appropriate
- Security review for script changes

## Safe Usage Guidance

1. Use metadata-first evidence.
2. Avoid passing full source code unless explicitly reviewed and necessary.
3. Do not provide secrets, production credentials, customer data, personal data, payment data, health data, or regulated data.
4. Run redaction before using notes that may contain sensitive values.
5. Review generated reports before sharing.
6. Remove unsupported legal, compliance, delivery, or business claims.
7. Preserve `Actual`, `Inferred`, and `Estimated` labels.

Example redaction:

```bash
python scripts/redact-secrets.py --input notes.md
```

Example safe analysis demonstration:

```bash
python scripts/safe-analysis-example.py
```

## Human Review Expectations

Generated reports are advisory only. Review every output for:

- Sensitive data
- Unsupported claims
- Incorrect assumptions
- Misleading estimates
- Overconfident language
- Legal or compliance implications
- Audience appropriateness

Do not share reports externally until a qualified human has reviewed them.

## Threat Awareness

Known risks include:

- Accidental source code leakage
- Secret exposure
- Misreported metrics
- AI hallucinations
- Compliance misuse
- Over-trust in AI-generated reports
- Unauthorized sharing
- Public repository misuse

See [docs/threat-model.md](docs/threat-model.md).

## Features

- End of day reports
- Standup reports
- Sprint progress reports
- Weekly engineering reports
- Release notes
- Demo video scripts
- Development intelligence reports
- Manager summaries
- CTO summaries
- Technical progress reports
- Git activity summarization
- Revision intelligence classification
- Prompt understanding analysis
- Claude usage and workload estimation
- Secret path filtering and redaction helpers
- Explicit `Actual`, `Inferred`, and `Estimated` labeling

## Architecture

```text
claude-dev-intelligence-reporter/
|-- SKILL.md
|-- SECURITY.md
|-- README.md
|-- templates/
|-- scripts/
|-- examples/
|-- docs/
`-- assets/
```

The skill uses progressive disclosure:

1. Claude reads the `name` and `description` in `SKILL.md` to decide when to use the skill.
2. Claude loads concise security and reporting instructions when triggered.
3. Claude reads templates or runs scripts only when needed for the requested report.

## Installation

Clone the repository:

```bash
git clone https://github.com/your-org/claude-dev-intelligence-reporter.git
cd claude-dev-intelligence-reporter
```

No third-party Python dependencies are required. The helper scripts use the Python standard library.

## Claude Installation Steps

Install as a Claude Skill by copying this repository into your Claude skills directory:

```bash
mkdir -p ~/.claude/skills
cp -R claude-dev-intelligence-reporter ~/.claude/skills/
```

If your environment uses a different skills directory, place the repository folder there. The folder must contain `SKILL.md` at its root.

Restart Claude Desktop or reload Claude Code so the skill metadata can be discovered.

## Example Usage

Ask Claude:

```text
Use claude-dev-intelligence-reporter to generate a short CTO/CEO EOD report from this session. Keep it concise and use the CTO/CEO EOD format.
```

```text
Use claude-dev-intelligence-reporter to generate an end-of-day report from today's git metadata. Avoid source code and redact sensitive values.
```

```text
Create a CTO summary for the current sprint. Include delivery confidence, technical risks, scalability concerns, and evidence labels.
```

```text
Generate release notes from the commits between v1.4.0 and HEAD. Do not include secrets or source snippets.
```

```text
Write a demo video walkthrough script for the new onboarding workflow from these redacted notes.
```

## Scripts

Generate a git evidence summary:

```bash
python scripts/git-summary.py --since "yesterday" --format markdown
```

Estimate revision intelligence from redacted notes:

```bash
python scripts/revision-analysis.py --input notes.md
```

Estimate workload and Claude usage signals:

```bash
python scripts/workload-analysis.py --git-summary git-summary.json --notes notes.md
```

Generate a report:

```bash
python scripts/report-generator.py --type weekly --git-summary git-summary.json --notes notes.md
```

Generate a concise CTO/CEO EOD report:

```bash
python scripts/report-generator.py --type cto-eod --git-summary git-summary.json --notes notes.md
```

Generate release notes:

```bash
python scripts/release-generator.py --git-summary git-summary.json
```

Generate a demo script:

```bash
python scripts/demo-script-generator.py --feature "Checkout redesign" --notes notes.md
```

Redact secrets:

```bash
python scripts/redact-secrets.py --input notes.md
```

## Screenshots Placeholders

Suggested screenshots for GitHub:

- Claude Desktop generating a weekly report with evidence labels
- Claude Code running `git-summary.py`
- Secret redaction example output
- Manager report preview
- Release notes preview

## Roadmap

- Add issue tracker adapters using metadata-first defaults.
- Add pull request intelligence with safe field selection.
- Add configurable organization report styles.
- Add richer test and CI evidence ingestion.
- Add JSON schema outputs for automation pipelines.
- Add optional policy profiles for regulated environments.

## Future Vision

The long-term goal is to make engineering work legible without forcing developers to become status-report writers or exposing sensitive data. The skill should remain transparent, auditable, privacy-preserving, and careful about uncertainty.

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) before opening an issue or pull request.

## License

Licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
