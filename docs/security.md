# Security Model

Claude Dev Intelligence Reporter is designed for local, transparent, user-controlled analysis.

## Security Commitments

- Privacy First.
- No Telemetry.
- No Tracking.
- No Analytics Collection.
- No Remote Uploads.
- Local Analysis Only.
- User Controlled.
- User Responsible For Compliance Validation.
- Open source and auditable.
- No hidden background operations.
- No obfuscated or minified scripts.
- No intentional reading of secrets.

## What The Tool Does

The tool helps Claude generate development reports from safe, user-controlled evidence such as:

- Git commit titles
- Git metadata
- Branch names
- File names
- PR titles
- Ticket names
- User-provided notes

## What The Tool Avoids By Default

- Full source code analysis
- Secret files
- Production credentials
- Sensitive configuration files
- Customer data
- Personal data
- Financial data
- Health data
- Payment card data

## Secret Exclusion Defaults

The repository ignores and filters common sensitive paths:

- `.env`
- `.env.*`
- `*.pem`
- `*.key`
- `*.pfx`
- `*.p12`
- `credentials.*`
- `secrets.*`
- `config.production.*`
- `node_modules/`
- `dist/`
- `build/`

## Repository Scanning Guidance

Before publishing, releasing, or using this project in a sensitive environment, run organization-approved scanning such as:

- GitHub secret scanning or an equivalent secret scanner.
- Dependency vulnerability review.
- Static analysis for script changes.
- Review of generated examples and screenshots.
- Review of issue and pull request attachments.

Do not rely on redaction alone. Redaction is a defense-in-depth measure for accidental exposure, not permission to process secrets.

## Redaction Behavior

Redaction helpers replace sensitive values with `********`.

Examples:

```text
API_KEY=********
JWT_SECRET=********
PASSWORD=********
DATABASE_URL=********
PRIVATE_KEY=********
```

Redaction is a safety layer, not a substitute for least-privilege input selection. Do not intentionally provide secrets to the tool.

## Least Privilege

Run analysis with the least repository access necessary:

- Prefer metadata summaries over full source code.
- Prefer date ranges and path filters.
- Avoid production config directories.
- Avoid exporting report drafts to shared locations before review.

## Auditability

All scripts are:

- Plain text Python.
- Standard-library only.
- Synchronous.
- User-invoked.
- Free of network calls.
- Free of background daemons.

Security reviewers should be able to inspect every command and data path.

## Human Review

All generated outputs require human review before being shared externally. AI-generated reports may include inferred or estimated information and should be checked against source evidence.

## AI Usage Risks

AI-generated reports may:

- Misclassify work.
- Infer incorrect business impact.
- Miss context outside the repository.
- Understate or overstate delivery risk.
- Produce wording that sounds more certain than the evidence supports.

Use the reports as advisory drafts and validate them before relying on them.
