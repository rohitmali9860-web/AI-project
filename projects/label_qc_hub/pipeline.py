"""End-to-end Smart Label Production & QC Pipeline unifying all three studio packages."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List

from projects.ai_workflow_engine import TaskNode, WorkflowEngine
from projects.gs1_barcode_studio import (
    audit_gs1_payload,
    audit_zpl_label,
    normalize_to_gtin14,
    parse_hri,
)
from projects.rfid_epc_studio import encode_sgtin96, validate_rfid_prn


@dataclass(frozen=True)
class SmartLabelJob:
    gtin: str
    serial: int
    batch_lot: str
    expiry_yymmdd: str
    company_prefix_len: int = 7
    filter_value: int = 1
    title: str = "SMART RFID + GS1 LABEL"


@dataclass
class ProductionAuditReport:
    passed: bool
    gtin14: str
    epc_hex: str
    epc_uri: str
    hri: str
    zpl_script: str
    findings: List[str] = field(default_factory=list)
    stages_executed: List[str] = field(default_factory=list)


def build_smart_label_zpl(title: str, gtin14: str, hri: str, payload: str, epc_hex: str) -> str:
    """Combines Zebra RFID ^RS8/^RFW encoding with GS1-128 ^BC and DataMatrix ^BX."""
    lines = [
        "^XA",
        "^PW812",
        "^LL1218",
        "^LH0,0",
        "^RS8,,,1",
        f"^RFW,H,1,12,1^FD{epc_hex}^FS",
        f"^FO30,30^A0N,40,40^FD{title}^FS",
        f"^FO30,90^A0N,26,26^FDGTIN-14: {gtin14} | EPC: {epc_hex}^FS",
        f"^FO30,150^BY2,3,110^BCN,110,N,N,N^FD>;>8{payload}^FS",
        f"^FO30,275^A0N,24,24^FD{hri}^FS",
        f"^FO560,150^BXN,6,200,,,,,_^FH_^FD_1{payload}^FS",
        "^XZ",
    ]
    return "\n".join(lines)


def run_smart_label_pipeline(job: SmartLabelJob) -> ProductionAuditReport:
    """Runs a 5-stage DAG workflow validating GS1 data, encoding SGTIN-96, and auditing ZPL+PRN."""
    engine = WorkflowEngine()

    def stage_normalize(ctx: Dict[str, object]) -> Dict[str, str]:
        gtin14 = normalize_to_gtin14(job.gtin)
        hri = f"(01){gtin14}(17){job.expiry_yymmdd}(10){job.batch_lot}(21){job.serial}"
        elements = parse_hri(hri)
        payload = "".join(f"{el.ai}{el.value}" for el in elements)
        return {"gtin14": gtin14, "hri": hri, "payload": payload}

    def stage_encode_rfid(ctx: Dict[str, object]) -> Dict[str, str]:
        norm = ctx["normalize_gs1"]
        assert isinstance(norm, dict)
        sgtin = encode_sgtin96(
            gtin14=norm["gtin14"],
            serial=job.serial,
            company_prefix_len=job.company_prefix_len,
            filter_value=job.filter_value,
        )
        return {"epc_hex": sgtin.epc_hex, "epc_uri": sgtin.tag_uri}

    def stage_render_zpl(ctx: Dict[str, object]) -> str:
        norm = ctx["normalize_gs1"]
        rfid = ctx["encode_rfid"]
        assert isinstance(norm, dict) and isinstance(rfid, dict)
        return build_smart_label_zpl(
            title=job.title,
            gtin14=norm["gtin14"],
            hri=norm["hri"],
            payload=norm["payload"],
            epc_hex=rfid["epc_hex"],
        )

    def stage_audit_all(ctx: Dict[str, object]) -> List[str]:
        norm = ctx["normalize_gs1"]
        zpl = ctx["render_zpl"]
        assert isinstance(norm, dict) and isinstance(zpl, str)
        findings: List[str] = []
        gs1_res = audit_gs1_payload(norm["hri"])
        zpl_res = audit_zpl_label(zpl)
        prn_res = validate_rfid_prn(zpl)
        findings.extend(gs1_res.findings)
        findings.extend(zpl_res.findings)
        findings.extend(prn_res.errors)
        return findings

    engine.register(TaskNode("normalize_gs1", stage_normalize))
    engine.register(TaskNode("encode_rfid", stage_encode_rfid, dependencies=["normalize_gs1"]))
    engine.register(TaskNode("render_zpl", stage_render_zpl, dependencies=["normalize_gs1", "encode_rfid"]))
    engine.register(TaskNode("audit_all", stage_audit_all, dependencies=["normalize_gs1", "render_zpl"]))

    report = engine.run()
    if not report.succeeded:
        errs = [
            f"{name}: {res.error}"
            for name, res in report.results.items()
            if res.error
        ]
        return ProductionAuditReport(
            passed=False,
            gtin14="",
            epc_hex="",
            epc_uri="",
            hri="",
            zpl_script="",
            findings=errs,
            stages_executed=report.execution_order,
        )

    norm_out = report.results["normalize_gs1"].output
    rfid_out = report.results["encode_rfid"].output
    zpl_out = report.results["render_zpl"].output
    findings = report.results["audit_all"].output

    return ProductionAuditReport(
        passed=len(findings) == 0,
        gtin14=norm_out["gtin14"],
        epc_hex=rfid_out["epc_hex"],
        epc_uri=rfid_out["epc_uri"],
        hri=norm_out["hri"],
        zpl_script=zpl_out,
        findings=findings,
        stages_executed=report.execution_order,
    )
