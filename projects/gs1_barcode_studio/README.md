# GS1 Barcode Studio (`projects/gs1_barcode_studio`)

A zero-dependency Python toolkit for GS1 barcode engineering, Zebra ZPL II label generation, and automated QC auditing — built for the **December 28, 2026 All-Time Record Milestone (125 Commits)**.

## Modules
- `check_digits.py` — GS1 Modulo-10 (GTIN-8/12/13/14, GLN-13, SSCC-18) and Code 128 Modulo-103 checksum engine
- `ai_schema.py` — Registry of fixed and variable-length GS1 Application Identifiers (AIs)
- `parser.py` — Raw FNC1/ASCII-29 (`\x1d`) scanner payload parser & parenthesized HRI parser
- `zpl_builder.py` — Zebra ZPL II generator with Code 128 (`^BC`) and GS1 DataMatrix (`^BX`)
- `validator.py` — Automated ZPL II & GS1 payload QC auditor

## Quick Start
```bash
python -m projects.gs1_barcode_studio.cli
python -m unittest projects.gs1_barcode_studio.test_studio
```
