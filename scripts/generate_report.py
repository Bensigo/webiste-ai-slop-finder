#!/usr/bin/env python3
"""
generate_report.py — scaffolds an empty AI slop audit report file.

Usage:
    python3 scripts/generate_report.py --domain example.com --output /path/to/outputs/

Writes: <output>/<domain>-ai-slop-report.md with the report skeleton pre-filled.
The agent fills in findings, strengths, and checklist items.

Options:
    --domain    Domain name of the audited site (e.g. stripe.com)  [required]
    --output    Directory to write the report file                  [default: ./]
    --help      Show this help message
"""

import argparse
import sys
from datetime import date
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(
        description="Scaffold an AI slop audit report file.",
        add_help=True,
    )
    parser.add_argument(
        "--domain",
        required=True,
        help="Domain name of the site being audited (e.g. stripe.com)",
    )
    parser.add_argument(
        "--output",
        default=".",
        help="Directory to write the report file (default: current directory)",
    )

    args = parser.parse_args()

    domain = args.domain.strip().lstrip("https://").lstrip("http://").split("/")[0]
    output_dir = Path(args.output)

    if not output_dir.exists():
        print(f"Error: output directory '{output_dir}' does not exist.", file=sys.stderr)
        print(f"Create it first: mkdir -p {output_dir}", file=sys.stderr)
        sys.exit(1)

    filename = f"{domain}-ai-slop-report.md"
    filepath = output_dir / filename
    today = date.today().isoformat()

    skeleton = f"""# AI Slop Audit — {domain}
**URL:** https://{domain}
**Date:** {today}
**Slop score:** FILL_IN / 46 patterns triggered

---

## Summary

FILL_IN: 2–3 sentences — what's strong, what's failing, overall verdict.

---

## Findings

### 🔴 High severity (FILL_IN found)

<!-- Add each finding in this format:
**[Pattern name]** — [Category]
Where: [exact element, section, or quoted copy]
Why it matters: [one sentence]
Fix: [one concrete action]
-->

FILL_IN or "None found"

---

### 🟡 Medium severity (FILL_IN found)

FILL_IN or "None found"

---

### 🟠 Low severity (FILL_IN found)

FILL_IN or "None found"

---

### ⚪ Unclear — needs visual confirmation

FILL_IN or "None"

---

## Strengths (do not change)

- FILL_IN

---

## Agent Fix Checklist

> Paste into Claude Code, Cursor, or your coding agent. Work top to bottom.
> Do not modify items in the "Do NOT change" section.

### Must fix (high severity)
- [ ] FILL_IN

### Should fix (medium severity)
- [ ] FILL_IN

### Consider fixing (low severity)
- [ ] FILL_IN

### Do NOT change
- FILL_IN
"""

    filepath.write_text(skeleton, encoding="utf-8")
    print(f"Created: {filepath}")
    print(f"Fill in the FILL_IN placeholders with your audit findings.")


if __name__ == "__main__":
    main()
