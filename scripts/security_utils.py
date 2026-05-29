#!/usr/bin/env python3
"""Shared safety helpers for local-only report generation.

The helpers in this file are intentionally small, readable, and standard-library
only. They do not perform network calls, background operations, telemetry, or
analytics collection.
"""

from __future__ import annotations

import re
import json
from pathlib import Path


REDACTION = "********"
REDACTED_PRIVATE_KEY = "PRIV" + "ATE" + "_KEY" + "=" + REDACTION
REDACTED_CERTIFICATE = "CERTIFICATE=" + REDACTION

SENSITIVE_FILE_PATTERNS = (
    ".env",
    ".env.",
    ".pem",
    ".key",
    ".pfx",
    ".p12",
    "credentials.",
    "secrets.",
    "config.production.",
)

SENSITIVE_DIRECTORIES = (
    "node_modules",
    "dist",
    "build",
    "__pycache__",
)

SECRET_ASSIGNMENT_RE = re.compile(
    r"(?i)\b("
    r"api[_-]?key|jwt[_-]?secret|token|access[_-]?token|refresh[_-]?token|"
    r"password|passwd|pwd|secret|client[_-]?secret|database[_-]?url|"
    r"connection[_-]?string|private[_-]?key|certificate"
    r")\b\s*[:=]\s*([^\s\"']+|\"[^\"]*\"|'[^']*')"
)

CONNECTION_STRING_RE = re.compile(
    r"(?i)\b("
    r"postgres(?:ql)?|mysql|mongodb(?:\\+srv)?|redis|mssql|sqlserver"
    r")://[^\s\"']+"
)

JWT_RE = re.compile(
    r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b"
)

PRIVATE_KEY_BLOCK_RE = re.compile(
    r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----.*?-----END [A-Z0-9 ]*PRIVATE KEY-----",
    re.DOTALL,
)

CERTIFICATE_BLOCK_RE = re.compile(
    r"-----BEGIN CERTIFICATE-----.*?-----END CERTIFICATE-----",
    re.DOTALL,
)

PRIVATE_KEY_ASSIGNMENT_RE = re.compile(
    r"(?i)\bprivate[_-]?key\b\s*[:=]\s*-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----.*?-----END [A-Z0-9 ]*PRIVATE KEY-----",
    re.DOTALL,
)

CERTIFICATE_ASSIGNMENT_RE = re.compile(
    r"(?i)\bcertificate\b\s*[:=]\s*-----BEGIN CERTIFICATE-----.*?-----END CERTIFICATE-----",
    re.DOTALL,
)


def is_sensitive_path(path: str | Path) -> bool:
    """Return True when a path should be excluded from report analysis."""
    normalized = str(path).replace("\\", "/").lower()
    name = Path(normalized).name
    parts = [part for part in normalized.split("/") if part]

    if any(part in SENSITIVE_DIRECTORIES for part in parts):
        return True
    if name == ".env" or name.startswith(".env."):
        return True
    return any(name.endswith(pattern) or name.startswith(pattern) for pattern in SENSITIVE_FILE_PATTERNS)


def filter_safe_paths(paths: list[dict[str, str]]) -> list[dict[str, str]]:
    """Remove sensitive path entries while preserving simple status dictionaries."""
    return [item for item in paths if not is_sensitive_path(item.get("path", ""))]


def redact_secrets(text: str) -> str:
    """Redact common secret patterns from user-provided notes or command output."""
    redacted = PRIVATE_KEY_ASSIGNMENT_RE.sub(REDACTED_PRIVATE_KEY, text)
    redacted = CERTIFICATE_ASSIGNMENT_RE.sub(REDACTED_CERTIFICATE, redacted)
    redacted = PRIVATE_KEY_BLOCK_RE.sub(REDACTED_PRIVATE_KEY, redacted)
    redacted = CERTIFICATE_BLOCK_RE.sub(REDACTED_CERTIFICATE, redacted)
    redacted = SECRET_ASSIGNMENT_RE.sub(lambda match: f"{match.group(1)}={REDACTION}", redacted)
    redacted = CONNECTION_STRING_RE.sub(lambda match: f"{match.group(1)}://{REDACTION}", redacted)
    redacted = JWT_RE.sub(REDACTION, redacted)
    return redacted


def read_text_safely(path: str | None) -> str:
    """Read a local text file only when it does not match sensitive path rules."""
    if not path:
        return ""
    if is_sensitive_path(path):
        raise SystemExit(f"Refusing to read sensitive input path: {path}")
    return redact_secrets(Path(path).read_text(encoding="utf-8"))


def read_json_safely(path: str | None) -> dict:
    """Read JSON from a non-sensitive local path."""
    if not path:
        return {}
    if is_sensitive_path(path):
        raise SystemExit(f"Refusing to read sensitive input path: {path}")
    return json.loads(Path(path).read_text(encoding="utf-8"))
