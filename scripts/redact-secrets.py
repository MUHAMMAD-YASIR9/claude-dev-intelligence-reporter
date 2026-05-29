#!/usr/bin/env python3
"""Redact common secret values from a local text file or standard input."""

from __future__ import annotations

import argparse
import sys

from security_utils import redact_secrets, read_text_safely


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", help="Optional local text file. Sensitive paths are refused.")
    args = parser.parse_args()

    text = read_text_safely(args.input) if args.input else sys.stdin.read()
    print(redact_secrets(text), end="")


if __name__ == "__main__":
    main()
