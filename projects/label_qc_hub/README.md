# Label QC Hub (`projects/label_qc_hub`)

The **2026 New Year's Eve Grand Finale** project unifying all three zero-dependency Python studios in this repository:
1. `projects/ai_workflow_engine` — DAG task orchestration
2. `projects/gs1_barcode_studio` — GTIN normalization, GS1-128 HRI parsing & ZPL II auditing
3. `projects/rfid_epc_studio` — Bit-exact SGTIN-96 RFID EPC encoding & Zebra PRN validation

## Quick Start
```bash
python -m projects.label_qc_hub.cli
python -m unittest projects.label_qc_hub.test_hub
```
