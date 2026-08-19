#!/usr/bin/env python3
"""Inspect the COEPOWER SVG engineering test reports stored as .docx files.

This is a small developer utility for a documents-only repository. It extracts
the headings, paragraphs, and measurement tables from each Word report and
prints a concise, reviewable summary — useful for spotting content changes in
diffs without opening Word.

Usage:
    python3 tools/inspect_reports.py [FILE ...]

With no arguments it discovers every .docx file in the repository root.
"""
from __future__ import annotations

import glob
import os
import sys

try:
    from docx import Document
except ImportError:  # pragma: no cover - guidance when env not set up
    sys.stderr.write(
        "python-docx is not installed. Run the environment install step "
        "(.cursor/install.sh) or: pip install --user python-docx\n"
    )
    raise SystemExit(1)

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def discover_docx() -> list[str]:
    return sorted(glob.glob(os.path.join(REPO_ROOT, "*.docx")))


def summarize(path: str) -> None:
    doc = Document(path)
    paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    tables = doc.tables

    print("=" * 72)
    print(os.path.basename(path))
    print("=" * 72)
    print(f"Paragraphs: {len(paragraphs)}    Tables: {len(tables)}")

    title = paragraphs[0] if paragraphs else "(no title)"
    print(f"Title: {title}")

    print("\nFirst paragraphs:")
    for line in paragraphs[1:6]:
        print(f"  - {line}")

    for idx, table in enumerate(tables, start=1):
        rows = len(table.rows)
        cols = len(table.columns) if rows else 0
        print(f"\nTable {idx}: {rows} rows x {cols} cols")
        for row in table.rows[: min(rows, 4)]:
            cells = [c.text.strip().replace("\n", " ") for c in row.cells]
            print("    | " + " | ".join(cells))
        if rows > 4:
            print(f"    ... (+{rows - 4} more rows)")
    print()


def main(argv: list[str]) -> int:
    files = argv[1:] or discover_docx()
    if not files:
        print("No .docx files found.")
        return 1
    for path in files:
        if not os.path.exists(path):
            sys.stderr.write(f"warning: {path} not found, skipping\n")
            continue
        summarize(path)
    print(f"Inspected {len(files)} document(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
