"""RFID EPC Studio: GS1 EPC Gen2 SGTIN-96 & SSCC-96 encoder/decoder and Zebra RFID PRN validator."""
from .partitions import SGTIN96_HEADER, SGTIN96_PARTITIONS, SSCC96_HEADER, SSCC96_PARTITIONS, PartitionSpec
from .prn_validator import PRNValidationReport, build_rfid_zpl, validate_rfid_prn
from .sgtin96 import SGTIN96, decode_sgtin96, encode_sgtin96
from .sscc96 import SSCC96, decode_sscc96, encode_sscc96

__version__ = "1.0.0"
__all__ = [
    "PRNValidationReport",
    "PartitionSpec",
    "SGTIN96",
    "SGTIN96_HEADER",
    "SGTIN96_PARTITIONS",
    "SSCC96",
    "SSCC96_HEADER",
    "SSCC96_PARTITIONS",
    "build_rfid_zpl",
    "decode_sgtin96",
    "decode_sscc96",
    "encode_sgtin96",
    "encode_sscc96",
    "validate_rfid_prn",
]
