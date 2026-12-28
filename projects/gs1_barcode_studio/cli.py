"""Runnable CLI demo for GS1 Barcode Studio."""
from __future__ import annotations

from .check_digits import compute_code128b_checksum, compute_gs1_check_digit, normalize_to_gtin14
from .parser import parse_hri, to_dict
from .validator import audit_gs1_payload, audit_zpl_label
from .zpl_builder import LabelSpec, ZPLBuilder


def main() -> int:
    base_gtin13 = "400638133393"
    check = compute_gs1_check_digit(base_gtin13)
    gtin13 = f"{base_gtin13}{check}"
    gtin14 = normalize_to_gtin14(gtin13)

    hri = f"(01){gtin14}(17)271231(10)BATCH2026"
    elements = parse_hri(hri)
    parsed = to_dict(elements)

    zpl = (
        ZPLBuilder(LabelSpec(title="GS1 STUDIO DEMO"))
        .add_header("GS1 BARCODE STUDIO -- SHIPPING LABEL")
        .add_text(30, 110, f"GTIN-14: {parsed['GTIN']}")
        .add_text(30, 150, f"LOT: {parsed['BATCH_LOT']}  EXP: {parsed['EXPIRY_DATE']}")
        .add_gs1_128(30, 210, elements)
        .add_gs1_datamatrix(560, 210, elements)
        .build()
    )

    zpl_audit = audit_zpl_label(zpl)
    gs1_audit = audit_gs1_payload(hri)
    c128_mod = compute_code128b_checksum("GS1-2026")

    print(f"GTIN-14={gtin14} Code128Mod103={c128_mod}")
    print(f"GS1 Audit passed={gs1_audit.passed} | ZPL Audit passed={zpl_audit.passed}")
    return 0 if (zpl_audit.passed and gs1_audit.passed) else 1


if __name__ == "__main__":
    raise SystemExit(main())
