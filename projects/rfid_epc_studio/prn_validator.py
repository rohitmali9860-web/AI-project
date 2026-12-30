"""Zebra RFID ZPL/PRN script builder (^RS8 / ^RFW,H) and compliance validator."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import List, Optional

from .sgtin96 import decode_sgtin96
from .sscc96 import decode_sscc96

RFW_PATTERN = re.compile(r"\^RFW,H(?:,[^^]*)?\^FD([0-9A-Fa-f]+)\^FS")


@dataclass
class PRNValidationReport:
    passed: bool
    scheme: Optional[str] = None
    epc_hex: Optional[str] = None
    decoded_uri: Optional[str] = None
    errors: List[str] = field(default_factory=list)


def build_rfid_zpl(epc_hex: str, human_text: str = "") -> str:
    """Builds a Zebra ZPL II RFID encoding + print script using ^RS8 and ^RFW,H."""
    cleaned = epc_hex.strip().upper()
    lines = [
        "^XA",
        "^RS8,,,1",
        f"^RFW,H,1,12,1^FD{cleaned}^FS",
        f"^FO40,40^A0N,34,34^FDEPC: {cleaned}^FS",
    ]
    if human_text:
        lines.append(f"^FO40,95^A0N,28,28^FD{human_text}^FS")
    lines.append("^XZ")
    return "\n".join(lines)


def validate_rfid_prn(prn_text: str) -> PRNValidationReport:
    """Audits a Zebra RFID PRN/ZPL script for ^XA/^XZ framing, ^RS setup, and valid EPC encoding."""
    errors: List[str] = []
    stripped = prn_text.strip()

    if not stripped.startswith("^XA"):
        errors.append("Missing ^XA start delimiter")
    if not stripped.endswith("^XZ"):
        errors.append("Missing ^XZ end delimiter")
    if "^RS" not in stripped:
        errors.append("Missing ^RS RFID setup command")

    match = RFW_PATTERN.search(stripped)
    if not match:
        errors.append("Missing ^RFW,H hex RFID write payload")
        return PRNValidationReport(passed=False, errors=errors)

    epc_hex = match.group(1).upper()
    scheme: Optional[str] = None
    decoded_uri: Optional[str] = None

    if len(epc_hex) != 24:
        errors.append(f"Expected 24-char 96-bit EPC hex, got {len(epc_hex)} chars")
    else:
        prefix = epc_hex[:2]
        try:
            if prefix == "30":
                decoded = decode_sgtin96(epc_hex)
                scheme = "SGTIN-96"
                decoded_uri = decoded.tag_uri
            elif prefix == "31":
                decoded = decode_sscc96(epc_hex)
                scheme = "SSCC-96"
                decoded_uri = decoded.tag_uri
            else:
                errors.append(f"Unsupported EPC header byte: 0x{prefix}")
        except ValueError as exc:
            errors.append(str(exc))

    return PRNValidationReport(
        passed=len(errors) == 0,
        scheme=scheme,
        epc_hex=epc_hex,
        decoded_uri=decoded_uri,
        errors=errors,
    )
