"""Comprehensive unit test suite for RFID EPC Studio."""
from __future__ import annotations

import unittest

from projects.rfid_epc_studio import (
    build_rfid_zpl,
    decode_sgtin96,
    decode_sscc96,
    encode_sgtin96,
    encode_sscc96,
    validate_rfid_prn,
)
from projects.rfid_epc_studio.partitions import gs1_check_digit


class TestSGTIN96(unittest.TestCase):
    def test_roundtrip_all_partitions(self) -> None:
        gtin14 = "04006381333931"
        for cp_len in range(6, 13):
            encoded = encode_sgtin96(gtin14, serial=987654321, company_prefix_len=cp_len, filter_value=1)
            self.assertEqual(len(encoded.epc_hex), 24)
            self.assertTrue(encoded.epc_hex.startswith("30"))
            decoded = decode_sgtin96(encoded.epc_hex)
            self.assertEqual(decoded.gtin14, gtin14)
            self.assertEqual(decoded.serial, 987654321)
            self.assertEqual(decoded.filter_value, 1)
            self.assertEqual(decoded.tag_uri, encoded.tag_uri)

    def test_rejects_bad_gtin_and_header(self) -> None:
        with self.assertRaises(ValueError):
            encode_sgtin96("04006381333939", serial=1)
        with self.assertRaises(ValueError):
            decode_sgtin96("310000000000000000000000")


class TestSSCC96(unittest.TestCase):
    def test_roundtrip_all_partitions(self) -> None:
        body = "30614141123456789"
        sscc18 = f"{body}{gs1_check_digit(body)}"
        for cp_len in range(6, 13):
            encoded = encode_sscc96(sscc18, company_prefix_len=cp_len, filter_value=2)
            self.assertEqual(len(encoded.epc_hex), 24)
            self.assertTrue(encoded.epc_hex.startswith("31"))
            self.assertTrue(encoded.epc_hex.endswith("000000"))
            decoded = decode_sscc96(encoded.epc_hex)
            self.assertEqual(decoded.sscc18, sscc18)
            self.assertEqual(decoded.filter_value, 2)
            self.assertEqual(decoded.pure_identity_uri, encoded.pure_identity_uri)

    def test_rejects_nonzero_reserved_bits(self) -> None:
        body = "30614141123456789"
        sscc18 = f"{body}{gs1_check_digit(body)}"
        encoded = encode_sscc96(sscc18)
        corrupted = encoded.epc_hex[:-1] + "1"
        with self.assertRaises(ValueError):
            decode_sscc96(corrupted)


class TestRFIDPRNValidator(unittest.TestCase):
    def test_valid_sgtin_and_sscc_prn_scripts(self) -> None:
        sgtin = encode_sgtin96("04006381333931", serial=42)
        prn1 = build_rfid_zpl(sgtin.epc_hex, human_text="ITEM 42")
        res1 = validate_rfid_prn(prn1)
        self.assertTrue(res1.passed, res1.errors)
        self.assertEqual(res1.scheme, "SGTIN-96")

        body = "00614141123456789"
        sscc = encode_sscc96(f"{body}{gs1_check_digit(body)}")
        prn2 = build_rfid_zpl(sscc.epc_hex, human_text="PALLET 1")
        res2 = validate_rfid_prn(prn2)
        self.assertTrue(res2.passed, res2.errors)
        self.assertEqual(res2.scheme, "SSCC-96")

    def test_detects_missing_rs_and_invalid_epc(self) -> None:
        bad_prn = "^XA^RFW,H^FD9911223344556677889900AA^FS^XZ"
        res = validate_rfid_prn(bad_prn)
        self.assertFalse(res.passed)
        self.assertGreaterEqual(len(res.errors), 2)


if __name__ == "__main__":
    unittest.main()
