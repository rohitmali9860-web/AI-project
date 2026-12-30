"""Bit-exact GS1 SSCC-96 EPC Gen2 encoder and decoder for logistic units."""
from __future__ import annotations

from dataclasses import dataclass

from .partitions import (
    SSCC96_HEADER,
    SSCC96_PARTITIONS,
    gs1_check_digit,
    partition_for_company_prefix_len,
)


@dataclass(frozen=True)
class SSCC96:
    filter_value: int
    partition: int
    company_prefix: str
    serial_reference: str
    sscc18: str
    epc_hex: str

    @property
    def pure_identity_uri(self) -> str:
        return f"urn:epc:id:sscc:{self.company_prefix}.{self.serial_reference}"

    @property
    def tag_uri(self) -> str:
        return f"urn:epc:tag:sscc-96:{self.filter_value}.{self.company_prefix}.{self.serial_reference}"


def encode_sscc96(
    sscc18: str,
    company_prefix_len: int = 7,
    filter_value: int = 2,
) -> SSCC96:
    """Encodes an 18-digit SSCC into a 96-bit SSCC-96 EPC hex string."""
    if len(sscc18) != 18 or not sscc18.isdigit():
        raise ValueError(f"SSCC-18 must be 18 digits, got {sscc18!r}")
    if gs1_check_digit(sscc18[:-1]) != int(sscc18[-1]):
        raise ValueError(f"Invalid SSCC-18 check digit: {sscc18!r}")
    if not (0 <= filter_value <= 7):
        raise ValueError("Filter value must be between 0 and 7")

    spec = partition_for_company_prefix_len(company_prefix_len, SSCC96_PARTITIONS)
    ext = sscc18[0]
    company_prefix = sscc18[1 : 1 + spec.company_prefix_digits]
    serial_reference = ext + sscc18[1 + spec.company_prefix_digits : 17]

    bits = (
        f"{SSCC96_HEADER:08b}"
        f"{filter_value:03b}"
        f"{spec.partition:03b}"
        f"{int(company_prefix):0{spec.company_prefix_bits}b}"
        f"{int(serial_reference):0{spec.item_or_serial_bits}b}"
        + ("0" * 24)
    )
    epc_hex = f"{int(bits, 2):024X}"
    return SSCC96(
        filter_value=filter_value,
        partition=spec.partition,
        company_prefix=company_prefix,
        serial_reference=serial_reference,
        sscc18=sscc18,
        epc_hex=epc_hex,
    )


def decode_sscc96(epc_hex: str) -> SSCC96:
    """Decodes a 24-character hex SSCC-96 EPC into its structured GS1 components."""
    cleaned = epc_hex.strip().upper()
    if len(cleaned) != 24:
        raise ValueError(f"SSCC-96 EPC hex must be 24 chars, got {len(cleaned)}")
    try:
        bits = f"{int(cleaned, 16):096b}"
    except ValueError as exc:
        raise ValueError(f"Invalid hex EPC: {epc_hex!r}") from exc

    header = int(bits[0:8], 2)
    if header != SSCC96_HEADER:
        raise ValueError(f"Expected SSCC-96 header 0x31, got 0x{header:02X}")

    filter_value = int(bits[8:11], 2)
    partition = int(bits[11:14], 2)
    if partition not in SSCC96_PARTITIONS:
        raise ValueError(f"Invalid SSCC-96 partition: {partition}")

    reserved = bits[72:96]
    if reserved != "0" * 24:
        raise ValueError("SSCC-96 trailing 24 reserved bits must be zero")

    spec = SSCC96_PARTITIONS[partition]
    cp_end = 14 + spec.company_prefix_bits
    sr_end = cp_end + spec.item_or_serial_bits

    cp_int = int(bits[14:cp_end], 2)
    sr_int = int(bits[cp_end:sr_end], 2)

    company_prefix = str(cp_int).zfill(spec.company_prefix_digits)
    serial_reference = str(sr_int).zfill(spec.item_or_serial_digits)
    body17 = serial_reference[0] + company_prefix + serial_reference[1:]
    sscc18 = f"{body17}{gs1_check_digit(body17)}"

    return SSCC96(
        filter_value=filter_value,
        partition=partition,
        company_prefix=company_prefix,
        serial_reference=serial_reference,
        sscc18=sscc18,
        epc_hex=cleaned,
    )
