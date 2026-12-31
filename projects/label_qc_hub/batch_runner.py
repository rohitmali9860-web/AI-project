"""High-throughput batch orchestrator for SmartLabelJob production lots."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable, List

from .pipeline import ProductionAuditReport, SmartLabelJob, run_smart_label_pipeline


@dataclass
class BatchSummary:
    total_jobs: int
    passed_jobs: int
    failed_jobs: int
    reports: List[ProductionAuditReport] = field(default_factory=list)

    @property
    def pass_rate(self) -> float:
        return (self.passed_jobs / self.total_jobs) if self.total_jobs else 0.0


def run_batch(jobs: Iterable[SmartLabelJob]) -> BatchSummary:
    reports = [run_smart_label_pipeline(job) for job in jobs]
    passed = sum(1 for r in reports if r.passed)
    failed = len(reports) - passed
    return BatchSummary(
        total_jobs=len(reports),
        passed_jobs=passed,
        failed_jobs=failed,
        reports=reports,
    )
