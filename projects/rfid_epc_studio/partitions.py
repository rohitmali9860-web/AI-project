"""GS1 EPC Tag Data Standard (TDS) partition tables for SGTIN-96 and SSCC-96."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

SGTIN96_HEADER = 0x30
SSCC96_HEADER = 0x31


@dataclass(frozen=True)
class PartitionSpec:
    partition: int
    company_prefix_bits: int
    company_prefix_digits: int
    item_or_serial_bits: int
    item_or_serial_digits: int


SGTIN96_PARTITIONS: Dict[int, PartitionSpec] = {
    0: PartitionSpec(0, 40, 12, 4, 1),
    1: PartitionSpec(1, 37, 11, 7, 2),
    2: PartitionSpec(2, 34, 10, 10, 3),
    3: PartitionSpec(3, 30, 9, 14, 4),
    4: PartitionSpec(4, 27, 8, 17, 5),
    5: PartitionSpec(5, 24, 7, 20, 6),
    6: PartitionSpec(6, 20, 6, 24, 7),
}

SSCC96_PARTITIONS: Dict[int, PartitionSpec] = {
    0: PartitionSpec(0, 40, 12, 18, 5),
    1: PartitionSpec(1, 37, 11, 21, 6),
    2: PartitionSpec(2, 34, 10, 24, 7),
    3: PartitionSpec(3, 30, 9, 28, 8),
    4: PartitionSpec(4, 27, 8, 31, 9),
    5: PartitionSpec(5, 24, 7, 34, 10),
    6: PartitionSpec(6, 20, 6, 38, 11),
}


def gs1_check_digit(body: str) -> int:
    total = 0
    for idx, ch in enumerate(reversed(body)):
        total += int(ch) * (3 if idx % 2 == 0 else 1)
    return (10 - (total % 10)) % 10


def partition_for_company_prefix_len(cp_digits: int, table: Dict[int, PartitionSpec]) -> PartitionSpec:
    for spec in table.values():
        if spec.company_prefix_digits == cp_digits:
            return spec
    raise ValueError(f"Unsupported GS1 company prefix length: {cp_digits} (expected 6..12)")
