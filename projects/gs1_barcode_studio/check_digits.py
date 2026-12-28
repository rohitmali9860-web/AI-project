"""GS1 Modulo-10 (GTIN-8/12/13/14, SSCC-18) and Code 128 Modulo-103 checksum engine."""
from __future__ import annotations

VALID_GS1_LENGTHS = (8, 12, 13, 14, 17, 18)


def compute_gs1_check_digit(payload: str) -> int:
    """Computes the standard GS1 Mod-10 check digit for a numeric payload without check digit."""
    if not payload or not payload.isdigit():
        raise ValueError("GS1 payload must contain only ASCII digits")
    total = 0
    for idx, ch in enumerate(reversed(payload)):
        weight = 3 if idx % 2 == 0 else 1
        total += int(ch) * weight
    return (10 - (total % 10)) % 10


def validate_gs1_number(code: str) -> bool:
    """Validates a full GS1 identifier (GTIN-8/12/13/14, GLN-13, SSCC-18)."""
    if not code or not code.isdigit() or len(code) not in VALID_GS1_LENGTHS:
        return False
    expected = compute_gs1_check_digit(code[:-1])
    return int(code[-1]) == expected


def normalize_to_gtin14(code: str) -> str:
    """Validates a GTIN-8/12/13/14 and zero-pads it to canonical 14-digit GTIN-14 form."""
    if len(code) not in (8, 12, 13, 14) or not validate_gs1_number(code):
        raise ValueError(f"Invalid GTIN code: {code!r}")
    return code.zfill(14)


def compute_code128b_checksum(text: str) -> int:
    """Computes Code 128 Set B (Start Code B = 104) Modulo-103 check value."""
    if not text:
        raise ValueError("Code 128B text must be non-empty")
    total = 104
    for pos, ch in enumerate(text, start=1):
        code_point = ord(ch)
        if code_point < 32 or code_point > 126:
            raise ValueError(f"Unsupported Code 128B character: {ch!r}")
        total += (code_point - 32) * pos
    return total % 103
