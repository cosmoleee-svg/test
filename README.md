# COEPOWER SVG Test Reports

This repository stores engineering test reports for the COEPOWER 10/20/30 kVAr
SVG (Static Var Generator) compensation devices, kept as Word documents:

- `KompanzasyonTestleri (1).docx` — Compensation (kompanzasyon) accuracy test results.
- `SicaklikTesti (1) (1).docx` — Temperature/oven (sıcaklık fırın) test results.

## Development environment

Because the content is Word documents, the Cloud Agent environment provides
tooling to extract, convert, and diff them (see `.cursor/environment.json`,
which runs `.cursor/install.sh`):

- [`pandoc`](https://pandoc.org/) — convert `.docx` to Markdown/plain text for review.
- [`python-docx`](https://python-docx.readthedocs.io/) — structured extraction of paragraphs/tables.

### Usage

Summarize every report (headings, paragraph counts, measurement tables):

```bash
python3 tools/inspect_reports.py
```

Convert a report to Markdown for a readable text diff:

```bash
pandoc "SicaklikTesti (1) (1).docx" -t gfm -o SicaklikTesti.md
```
