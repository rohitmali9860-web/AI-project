"""End-to-end integration tests for Label QC Hub spanning all 3 studio packages."""
from __future__ import annotations

import unittest

from projects.label_qc_hub import SmartLabelJob, run_batch, run_smart_label_pipeline


class TestLabelQCHub(unittest.TestCase):
    def test_end_to_end_smart_label_pipeline(self) -> None:
        job = SmartLabelJob(
            gtin="4006381333931",
            serial=20261231,
            batch_lot="FINALE26",
            expiry_yymmdd="271231",
        )
        rep = run_smart_label_pipeline(job)
        self.assertTrue(rep.passed, rep.findings)
        self.assertEqual(rep.gtin14, "04006381333931")
        self.assertTrue(rep.epc_hex.startswith("30"))
        self.assertIn("^RFW,H", rep.zpl_script)
        self.assertIn("^BCN", rep.zpl_script)
        self.assertIn("^BXN", rep.zpl_script)

    def test_rejects_invalid_gtin_gracefully(self) -> None:
        bad = SmartLabelJob(
            gtin="4006381333939",
            serial=1,
            batch_lot="BAD",
            expiry_yymmdd="271231",
        )
        rep = run_smart_label_pipeline(bad)
        self.assertFalse(rep.passed)
        self.assertTrue(len(rep.findings) >= 1)

    def test_batch_runner_summary_metrics(self) -> None:
        jobs = [
            SmartLabelJob(gtin="4006381333931", serial=10, batch_lot="L1", expiry_yymmdd="271231"),
            SmartLabelJob(gtin="036000291452", serial=11, batch_lot="L1", expiry_yymmdd="271231"),
            SmartLabelJob(gtin="4006381333939", serial=12, batch_lot="L1", expiry_yymmdd="271231"),
        ]
        summary = run_batch(jobs)
        self.assertEqual(summary.total_jobs, 3)
        self.assertEqual(summary.passed_jobs, 2)
        self.assertEqual(summary.failed_jobs, 1)
        self.assertAlmostEqual(summary.pass_rate, 2 / 3)


if __name__ == "__main__":
    unittest.main()
