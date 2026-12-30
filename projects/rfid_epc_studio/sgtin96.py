"""Bit-exact GS1 SGTIN-96 EPC Gen2 encoder and decoder."""
from __future__ import annotations

from dataclasses import dataclass

from .partitions import (
    SGTIN96_HEADER,
    SGTIN96_PARTITIONS,
    gs1_check_digit,
    partition_for_company_prefix_len,
)

MAX_SGTIN_SERIAL = (1 << 38) - 1


@dataclass(frozen=True)
class SGTIN96:
    filter_value: int
    partition: int
    company_prefix: str
    item_reference: str
    serial: int
    gtin14: str
    epc_hex: str

    @property
    def pure_identity_uri(self) -> str:
        return f"urn:epc:id:sgtin:{self.company_prefix}.{self.item_reference}.{self.serial}"

    @property
    def tag_uri(self) -> str:
        return f"urn:epc:tag:sgtin-96:{self.filter_value}.{self.company_prefix}.{self.item_reference}.{self.serial}"


def encode_sgtin96(
    gtin14: str,
    serial: int,
    company_prefix_len: int = 7,
    filter_value: int = 1,
) -> SGTIN96:
    """Encodes a 14-digit GTIN and integer serial into a 96-bit SGTIN-96 EPC hex string."""
    if len(gtin14) != 14 or not gtin14.isdigit():
        raise ValueError(f"GTIN-14 must be 14 digits, got {gtin14!r}")
    if gs1_check_digit(gtin14[:-1]) != int(gtin14[-1]):
        raise ValueError(f"Invalid GTIN-14 check digit: {gtin14!r}")
    if not (0 <= filter_value <= 7):
        raise ValueError("Filter value must be between 0 and 7")
    if not (0 <= serial <= MAX_SGTIN_SERIAL):
        raise ValueError(f"Serial must be between 0 and {MAX_SGTIN_SERIAL}")

    spec = partition_for_company_prefix_len(company_prefix_len, SGTIN96_PARTITIONS)
    indicator = gtin14[0]
    company_prefix = gtin14[1 : 1 + spec.company_prefix_digits]
    item_reference = indicator + gtin14[1 + spec.company_prefix_digits : 13]

    bits = (
        f"{SGTIN96_HEADER:08b}"
        f"{filter_value:03b}"
        f"{spec.partition:03b}"
        f"{int(company_prefix):0{spec.company_prefix_bits}b}"
        f"{int(item_reference):0{spec.item_or_serial_bits}b}"
        f"{serial:038b}"
    )
    epc_hex = f"{int(bits, 2):024X}"
    return SGTIN96(
        filter_value=filter_value,
        partition=spec.partition,
        company_prefix=company_prefix,
        item_reference=item_reference,
        serial=serial,
        gtin14=gtin14,
        epc_hex=epc_hex,
    )


def decode_sgtin96(epc_hex: str) -> SGTIN96:
    """Decodes a 24-character hex SGTIN-96 EPC into its structured GS1 components."""
    cleaned = epc_hex.strip().upper()
    if len(cleaned) != 24:
        raise ValueError(f"SGTIN-96 EPC hex must be 24 chars, got {len(cleaned)}")
    try:
        bits = f"{int(cleaned, 16):096b}"
    except ValueError as exc:
        raise ValueError(f"Invalid hex EPC: {epc_hex!r}") from exc

    header = int(bits[0:8], 2)
    if header != SGTIN96_HEADER:
        raise ValueError(f"Expected SGTIN-96 header 0x30, got 0x{header:02X}")

    filter_value = int(bits[8:11], 2)
    partition = int(bits[11:14], 2)
    if partition not in SGTIN96_PARTITIONS:
        raise ValueError(f"Invalid SGTIN-96 partition: {partition}")

    spec = SGTIN96_PARTITIONS[partition]
    cp_end = 14 + spec.company_prefix_bits
    ir_end = cp_end + spec.item_or_serial_bits

    cp_int = int(bits[14:cp_end], 2)
    ir_int = int(bits[cp_end:ir_end], 2)
    serial = int(bits[ir_end:96], 2)

    company_prefix = str(cp_int).zfill(spec.company_prefix_digits)
    item_reference = str(ir_int).zfill(spec.item_or_serial_digits)
    body13 = item_reference[0] + company_prefix + item_reference[1:]
    gtin14 = f"{body13}{gs1_check_digit(body13)}"

    return SGTIN96(
        filter_value=filter_value,
        partition=partition,
        company_prefix=company_prefix,
        item_reference=item_reference,
        serial=serial,
        gtin14=gtin14,
        epc_hex=cleaned,
    )
