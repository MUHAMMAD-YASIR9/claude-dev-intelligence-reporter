---
name: Security review
about: Request review of a security, privacy, or compliance-related concern
title: "[Security Review]: "
labels: security
assignees: ""
---

## Summary

Describe the concern at a high level. Do not include active secrets, tokens, credentials, customer data, personal data, production logs, or proprietary source code.

## Area

- [ ] Secret handling
- [ ] Redaction
- [ ] Privacy
- [ ] Local-only behavior
- [ ] Documentation
- [ ] GitHub Actions
- [ ] Other

## Risk Description


## Suggested Remediation


## Sensitive Data Check

- [ ] I did not include secrets, credentials, private keys, certificates, or tokens.
- [ ] I did not include customer data, personal data, payment data, health data, or regulated data.
- [ ] I used redacted examples such as `API_KEY=********`.

## Responsible Disclosure Note

If this concern could expose real secrets or sensitive data, open only a minimal public issue asking maintainers to establish a private disclosure path.
