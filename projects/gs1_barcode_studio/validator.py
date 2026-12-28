"""End-to-end GS1 barcode and ZPL II label quality control (QC) auditor."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import List

from .parser import GS1ParseError, parse_hri, parse_raw_gs1


@dataclass
class QCAuditResult:
    passed: bool
    checks_run: int
    findings: List[str] = field(default_factory=list)


def audit_zpl_label(zpl_code: str) -> QCAuditResult:
    """Audits a ZPL II script for structural delimiters, barcode fields, and balanced ^FS tags."""
    findings: List[str] = []
    checks = 4

    stripped = zpl_code.strip()
    if not stripped.startswith("^XA"):
        findings.append("Missing opening ^XA label format delimiter")
    if not stripped.endswith("^XZ"):
        findings.append("Missing closing ^XZ label format delimiter")
    if stripped.count("^FD") != stripped.count("^FS") and stripped.count("^FO") > stripped.count("^FS"):
        findings.append("Unbalanced ^FD / ^FS field data delimiters")
    if "^BC" not in stripped and "^BX" not in stripped:
        findings.append("Label contains no Code 128 (^BC) or DataMatrix (^BX) barcode")

    return QCAuditResult(passed=len(findings) == 0, checks_run=checks, findings=findings)


def audit_gs1_payload(payload: str) -> QCAuditResult:
    """Audits either an HRI or raw GS1-128 string against GS1 schema and check-digit rules."""
    try:
        elements = parse_hri(payload) if payload.strip().startswith("(") else parse_raw_gs1(payload)
        if not elements:
            return QCAuditResult(passed=False, checks_run=1, findings=["Empty GS1 payload"])
        return QCAuditResult(passed=True, checks_run=len(elements) + 1)
    except GS1ParseError as exc:
        return QCAuditResult(passed=False, checks_run=1, findings=[str(exc)])
