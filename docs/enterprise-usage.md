# Enterprise Usage Guidance

This guide helps security, compliance, and engineering teams evaluate and safely use Claude Dev Intelligence Reporter.

## Recommended Review Before Adoption

Review:

- `SKILL.md`
- `scripts/`
- `docs/security.md`
- `docs/privacy.md`
- `docs/compliance.md`
- `docs/threat-model.md`
- `.gitignore`
- `SECURITY.md`

## Safe Input Sources

Prefer:

- Git commit titles.
- PR titles.
- User-provided notes.
- Branch names.
- File names.
- Ticket names.
- Release milestone names.

Avoid by default:

- Full source code.
- Secret files.
- Production credentials.
- Sensitive configs.
- Customer data.
- Personal data.
- Financial data.
- Payment card data.
- Health data.

## Recommended GitHub Settings

- Enable branch protection.
- Require pull request approvals.
- Enable secret scanning.
- Enable Dependabot alerts and updates.
- Require MFA for maintainers.
- Add CODEOWNERS for sensitive paths.
- Consider signed commits.
- Require security review for script changes.

## Suggested Operating Procedure

1. Generate reports from metadata and redacted notes.
2. Review output for sensitive data.
3. Validate all actual, inferred, and estimated claims.
4. Remove unsupported business, legal, or compliance conclusions.
5. Share only through approved internal channels.
6. Keep external reports concise and sanitized.

## Governance Notes

The tool is advisory only. It can support engineering communication workflows, but it does not replace:

- Secure SDLC controls.
- Compliance evidence collection.
- Legal review.
- Security review.
- Manager approval.
- Change management.
