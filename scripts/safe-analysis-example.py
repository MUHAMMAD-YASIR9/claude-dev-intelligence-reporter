#!/usr/bin/env python3
"""Show safe analysis inputs and excluded sensitive paths."""

from __future__ import annotations

from security_utils import is_sensitive_path, redact_secrets


EXAMPLE_PATHS = [
    "README.md",
    "src/components/Checkout.tsx",
    ".env",
    ".env.production",
    "certs/service.pem",
    "secrets.local",
    "config.production.yaml",
    "node_modules/package/index.js",
    "dist/app.js",
    "build/output.js",
]

EXAMPLE_TEXT = """API_KEY=example
JWT_SECRET=sample
PASSWORD=sample
DATABASE_URL=sample
-----BEGIN PRIVATE KEY-----sample-----END PRIVATE KEY-----
"""


def main() -> None:
    print("# Safe Analysis Example")
    print()
    print("## Path Filtering")
    for path in EXAMPLE_PATHS:
        status = "EXCLUDED" if is_sensitive_path(path) else "SAFE_METADATA"
        print(f"- {status}: {path}")
    print()
    print("## Redaction")
    print(redact_secrets(EXAMPLE_TEXT), end="")


if __name__ == "__main__":
    main()
