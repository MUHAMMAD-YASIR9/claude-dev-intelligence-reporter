# Threat Model

## Scope

This threat model covers the Claude Skill instructions, local helper scripts, templates, documentation, and generated report workflows.

## Assets To Protect

- Source code.
- Secrets and credentials.
- Private keys and certificates.
- Customer data.
- Personal data.
- Regulated data.
- Proprietary architecture details.
- Internal delivery plans.
- Compliance-sensitive reports.

## Threats

### Accidental Source Code Leakage

Risk: A user may paste source code, diffs, or proprietary implementation details into a report prompt or generated output.

Mitigations:

- Prefer commit titles, file names, branch names, PR titles, ticket names, and notes.
- Avoid full source code analysis by default.
- Redact sensitive values.
- Require human review before sharing.

### Secret Exposure

Risk: Environment files, keys, tokens, connection strings, or certificates may appear in notes or file content.

Mitigations:

- `.gitignore` excludes common secret file patterns.
- `scripts/security_utils.py` filters sensitive paths.
- `scripts/redact-secrets.py` demonstrates automatic redaction.
- Users should run repository secret scanning.

### Misreported Metrics

Risk: AI-generated reports may present estimated or inferred values as facts.

Mitigations:

- Reports must label `Actual`, `Inferred`, and `Estimated`.
- Exact token/session/productivity metrics must not be invented.
- Human review is required.

### AI Hallucinations

Risk: AI may produce unsupported claims about work completed, risks, or business impact.

Mitigations:

- Use local evidence and explicit confidence.
- Review outputs against source evidence.
- Avoid claiming formal approval, assured accuracy, or legal conclusions.

### Compliance Misuse

Risk: Users may treat generated reports as compliance evidence without validation.

Mitigations:

- Compliance disclaimers are explicit.
- Outputs are advisory only.
- Organizations remain responsible for policy and regulatory review.

### Over-Trust In AI Reports

Risk: Stakeholders may over-trust polished summaries.

Mitigations:

- Include evidence notes and assumptions.
- Preserve uncertainty.
- Keep human approval in the workflow.

### Unauthorized Sharing

Risk: A report may be shared externally with internal details.

Mitigations:

- Review report audience before sharing.
- Redact sensitive project names, customer names, and internal architecture details as needed.
- Use organization-approved communication channels.

### Public Repository Misuse

Risk: Users may open issues or examples containing secrets or proprietary data.

Mitigations:

- Security policy and contribution guidelines warn against posting sensitive data.
- Maintainers may remove sensitive content.

## Out Of Scope

- Security of the user's AI provider or hosted environment.
- Security of external issue trackers or git hosts.
- Organization-specific compliance determinations.
- Legal review.
