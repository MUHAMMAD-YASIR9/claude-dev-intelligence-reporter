# Contributing

Thank you for improving Claude Dev Intelligence Reporter.

## Principles

- Security over features.
- Privacy over convenience.
- Transparency over automation.
- Human review over AI assumptions.
- Preserve evidence integrity: do not add features that encourage fake precision.
- Do not add telemetry, tracking, analytics collection, hidden network calls, or remote upload behavior.
- Do not add obfuscated, minified, or hard-to-audit scripts.
- Keep `SKILL.md` concise and move detailed mechanics into scripts, templates, or docs.
- Prefer deterministic scripts for repeated analysis.
- Keep outputs useful for real engineering teams, not only impressive in demos.

## Sensitive Data Rules

Never include the following in issues, pull requests, examples, tests, docs, or screenshots:

- Secrets or credentials.
- API keys or tokens.
- Private keys or certificates.
- Customer data.
- Personal data.
- Payment card data.
- Health data.
- Production configuration.
- Proprietary source code unless you own it and it is intentionally contributed.

Use redacted values such as:

```text
API_KEY=********
JWT_SECRET=********
DATABASE_URL=********
```

## Development Setup

This repository uses Python standard library scripts and Markdown assets. No dependency installation is required for core usage.

Run script checks:

```bash
python -m compileall scripts
```

Try a local git summary:

```bash
python scripts/git-summary.py --format markdown
```

Run the safe analysis example:

```bash
python scripts/safe-analysis-example.py
```

Run redaction on local notes before using them in report generation:

```bash
python scripts/redact-secrets.py --input notes.md
```

## Pull Request Guidelines

- Explain the user problem being solved.
- Explain any security, privacy, or compliance impact.
- Include before/after examples for report output changes.
- Add or update examples when adding a report type.
- Keep generated claims labeled as `Actual`, `Inferred`, or `Estimated`.
- Avoid exact token/session metrics unless the input source provides exact values.
- Confirm that new scripts are readable, transparent, standard-library preferred, and free of network calls unless explicitly reviewed and documented.
- Confirm that secret filtering and redaction behavior is preserved.

## Reporting Issues

Please include:

- Requested report type
- Input evidence shape, such as git history, notes, commits, or issue text
- Expected behavior
- Actual output
- Any unsupported or overconfident claim in the generated report

Do not include sensitive data in public issues. If the issue involves a potential vulnerability, follow [SECURITY.md](SECURITY.md).
