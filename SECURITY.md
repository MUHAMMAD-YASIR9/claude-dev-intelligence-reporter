# Security Policy

Claude Dev Intelligence Reporter is security-first, privacy-first, and local-analysis oriented.

## Security Position

- Privacy First.
- No Telemetry.
- No Tracking.
- No Analytics Collection.
- No Remote Uploads.
- No hidden network calls.
- No obfuscated code.
- Local Analysis Only.
- User Controlled.
- User Responsible For Compliance Validation.
- User-controlled inputs and outputs.
- Human review required before external sharing.

This project is an AI-assisted reporting utility. It is intended to assist with engineering communication, not to provide legal, compliance, audit, financial, or security assurance.

## Supported Versions

Security fixes are accepted for the current public version of the project. Because this project is early-stage, users should evaluate the latest revision before adoption.

## Reporting A Vulnerability

Please do not include secrets, proprietary source code, customer data, production logs, or regulated data in public issues.

When reporting a vulnerability:

- Describe the issue and affected files.
- Include minimal reproduction steps.
- Redact all sensitive values.
- Note whether the issue could cause data exposure, secret exposure, unsafe report generation, or compliance misuse.

If a private disclosure channel is not yet listed for your deployment, open a public issue with a minimal, non-sensitive description asking maintainers to establish a private contact path.

## Security Review Expectations

Organizations should review:

- `SKILL.md`
- `scripts/`
- `docs/security.md`
- `docs/privacy.md`
- `docs/compliance.md`
- `docs/threat-model.md`
- `.gitignore`

The scripts are intentionally plain Python using the standard library. They are designed to be readable and auditable.

## Compliance Disclaimer

This project has not undergone formal assessment for SOC 2, PCI DSS, HIPAA, ISO 27001, FedRAMP, or any other regulatory framework. It is intended to assist teams that need evidence-aware reporting practices. Users are responsible for validating outputs and ensuring use aligns with organizational policies, contracts, laws, and compliance obligations.
