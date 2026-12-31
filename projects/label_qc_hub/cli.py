"""Runnable CLI demo executing a full Smart Barcode + RFID QC batch."""
from __future__ import annotations

from .batch_runner import run_batch
from .pipeline import SmartLabelJob


def main() -> int:
    jobs = [
        SmartLabelJob(gtin="4006381333931", serial=1001, batch_lot="NYE2026", expiry_yymmdd="271231"),
        SmartLabelJob(gtin="4006381333931", serial=1002, batch_lot="NYE2026", expiry_yymmdd="271231"),
        SmartLabelJob(gtin="036000291452", serial=1003, batch_lot="NYE2026", expiry_yymmdd="280630"),
    ]
    summary = run_batch(jobs)
    print(f"Batch complete: passed={summary.passed_jobs}/{summary.total_jobs} pass_rate={summary.pass_rate:.0%}")
    for rep in summary.reports:
        print(f"  GTIN14={rep.gtin14} EPC={rep.epc_hex} passed={rep.passed}")
    return 0 if summary.failed_jobs == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
