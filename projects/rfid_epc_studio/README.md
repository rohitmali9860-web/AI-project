# RFID EPC Studio (`projects/rfid_epc_studio`)

A zero-dependency Python toolkit for GS1 EPC Gen2 UHF RFID encoding/decoding (`SGTIN-96`, `SSCC-96`) and Zebra ZPL II RFID PRN script validation — built for the **December 30, 2026 All-Time Record Milestone (150 Commits)**.

## Modules
- `partitions.py` — Official GS1 EPC Tag Data Standard partition tables (`0..6`)
- `sgtin96.py` — Bit-exact 96-bit `SGTIN-96` (`0x30`) encoder, decoder & EPC URI builder
- `sscc96.py` — Bit-exact 96-bit `SSCC-96` (`0x31`) encoder, decoder & EPC URI builder
- `prn_validator.py` — Zebra `^RS8` / `^RFW,H` RFID ZPL generator and compliance validator

## Quick Start
```bash
python -m projects.rfid_epc_studio.cli
python -m unittest projects.rfid_epc_studio.test_rfid
```
