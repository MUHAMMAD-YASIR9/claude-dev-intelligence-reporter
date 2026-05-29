# Privacy Model

Claude Dev Intelligence Reporter follows a privacy-first model.

## Privacy Position

- Privacy First.
- No Telemetry.
- No Tracking.
- No Analytics Collection.
- No Remote Uploads.
- No automatic source code transfer.
- Local Analysis Only.
- User Controlled.
- User Responsible For Compliance Validation.

## Data Flow

The helper scripts operate on local inputs supplied by the user:

```text
local git metadata / local notes
        |
        v
local script execution
        |
        v
local Markdown or JSON output
```

There is no built-in network transmission path.

## Data Minimization

Prefer the smallest useful evidence set:

- Commit subjects instead of full diffs.
- File names instead of file contents.
- Ticket titles instead of full ticket bodies.
- Redacted notes instead of raw logs.
- Summary-level PR metadata instead of complete review threads.

## Sensitive Data

Do not provide:

- Customer data.
- Personal data.
- Protected health information.
- Payment card data.
- Financial account data.
- Authentication secrets.
- Production credentials.
- Private keys or certificates.
- Proprietary source excerpts that are not needed for the report.

## User Responsibility

Users are responsible for validating whether local use, generated reports, and any external sharing align with organizational policies, contracts, laws, and compliance obligations.

## AI Privacy Risk

If the skill is used inside a hosted AI product, the privacy properties of that product also apply. Review your AI provider, enterprise settings, retention policies, and data-processing terms before using regulated or confidential data.

## No Remote Uploads By This Project

The repository does not include code that uploads files, sends repository contents to external services, starts background sync, or collects analytics. If a fork adds network behavior, it should be treated as a material privacy and security change requiring review.
