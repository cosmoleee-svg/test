#!/usr/bin/env bash
# Idempotent environment bootstrap for this documents-only repository.
# The repo holds COEPOWER SVG engineering test reports as Word (.docx) files,
# so the dev environment provides tooling to extract, convert, and diff them.
set -euo pipefail

# System package: pandoc converts .docx to Markdown/plain text for review & diffs.
if ! command -v pandoc >/dev/null 2>&1; then
  sudo apt-get update -qq
  sudo apt-get install -y --no-install-recommends pandoc
fi

# Python library: python-docx enables structured extraction of tables/paragraphs.
python3 -m pip install --user --break-system-packages python-docx==1.1.2

echo "Environment ready: pandoc $(pandoc --version | head -1 | awk '{print $2}'), python-docx installed."
