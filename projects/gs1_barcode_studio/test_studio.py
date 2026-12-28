"""Comprehensive unit test suite for GS1 Barcode Studio."""
from __future__ import annotations

import unittest

from projects.gs1_barcode_studio import (
    GROUP_SEPARATOR,
    GS1ParseError,
    ZPLBuilder,
    audit_gs1_payload,
    audit_zpl_label,
    compute_code128b_checksum,
    compute_gs1_check_digit,
    format_hri,
    normalize_to_gtin14,
    parse_hri,
    parse_raw_gs1,
    to_dict,
    validate_gs1_number,
)


class TestCheckDigits(unittest.TestCase):
    def test_ean13_and_upca(self) -> None:
        self.assertEqual(compute_gs1_check_digit("400638133393"), 1)
        self.assertTrue(validate_gs1_number("4006381333931"))
        self.assertFalse(validate_gs1_number("4006381333932"))
        self.assertEqual(compute_gs1_check_digit("03600029145"), 2)
        self.assertTrue(validate_gs1_number("036000291452"))

    def test_sscc18_and_gtin14_normalization(self) -> None:
        sscc_body = "00614141123456789"
        cd = compute_gs1_check_digit(sscc_body)
        self.assertTrue(validate_gs1_number(f"{sscc_body}{cd}"))
        self.assertEqual(normalize_to_gtin14("4006381333931"), "04006381333931")

    def test_code128b_mod103(self) -> None:
        checksum = compute_code128b_checksum("Code 128")
        self.assertTrue(0 <= checksum < 103)
        with self.assertRaises(ValueError):
            compute_code128b_checksum("")


class TestGS1Parser(unittest.TestCase):
    def test_parse_hri_and_format_roundtrip(self) -> None:
        hri = "(01)04006381333931(17)271231(10)LOT99(21)SN0001"
        elements = parse_hri(hri)
        self.assertEqual(format_hri(elements), hri)
        mapping = to_dict(elements)
        self.assertEqual(mapping["GTIN"], "04006381333931")
        self.assertEqual(mapping["BATCH_LOT"], "LOT99")
        self.assertEqual(mapping["SERIAL"], "SN0001")

    def test_parse_raw_gs1_with_group_separator(self) -> None:
        raw = f"]C1010400638133393110LOT42{GROUP_SEPARATOR}21SER987"
        elements = parse_raw_gs1(raw)
        mapping = to_dict(elements)
        self.assertEqual(mapping["GTIN"], "04006381333931")
        self.assertEqual(mapping["BATCH_LOT"], "LOT42")
        self.assertEqual(mapping["SERIAL"], "SER987")

    def test_rejects_bad_check_digit_and_invalid_date(self) -> None:
        with self.assertRaises(GS1ParseError):
            parse_hri("(01)04006381333939")
        with self.assertRaises(GS1ParseError):
            parse_hri("(17)271399")


class TestZPLAndAudit(unittest.TestCase):
    def test_zpl_generation_and_qc_pass(self) -> None:
        elements = parse_hri("(01)04006381333931(10)B01")
        zpl = (
            ZPLBuilder()
            .add_header("UNIT TEST LABEL")
            .add_gs1_128(30, 120, elements)
            .add_gs1_datamatrix(500, 120, elements)
            .build()
        )
        res = audit_zpl_label(zpl)
        self.assertTrue(res.passed, res.findings)
        self.assertTrue(audit_gs1_payload("(01)04006381333931(10)B01").passed)

    def test_zpl_audit_detects_missing_delimiters(self) -> None:
        res = audit_zpl_label("^FO10,10^FDNO_WRAPPER^FS")
        self.assertFalse(res.passed)
        self.assertGreaterEqual(len(res.findings), 2)


if __name__ == "__main__":
    unittest.main()
