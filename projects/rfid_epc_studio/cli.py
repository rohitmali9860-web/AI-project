"""Runnable CLI demo for RFID EPC Studio."""
from __future__ import annotations

from .partitions import gs1_check_digit
from .prn_validator import build_rfid_zpl, validate_rfid_prn
from .sgtin96 import decode_sgtin96, encode_sgtin96
from .sscc96 import decode_sscc96, encode_sscc96


def main() -> int:
    gtin14 = "04006381333931"
    sgtin = encode_sgtin96(gtin14=gtin14, serial=123456789, company_prefix_len=7, filter_value=1)
    rt_sgtin = decode_sgtin96(sgtin.epc_hex)

    sscc_body = "00614141123456789"
    sscc18 = f"{sscc_body}{gs1_check_digit(sscc_body)}"
    sscc = encode_sscc96(sscc18=sscc18, company_prefix_len=7, filter_value=2)
    rt_sscc = decode_sscc96(sscc.epc_hex)

    prn = build_rfid_zpl(sgtin.epc_hex, human_text=f"GTIN-14: {gtin14}")
    report = validate_rfid_prn(prn)

    print(f"SGTIN-96 EPC={sgtin.epc_hex} URI={rt_sgtin.tag_uri}")
    print(f"SSCC-96  EPC={sscc.epc_hex} URI={rt_sscc.tag_uri}")
    print(f"PRN Validation passed={report.passed} scheme={report.scheme}")
    return 0 if report.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
