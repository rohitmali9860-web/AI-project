"""GS1-128 raw FNC1/GS and Human-Readable Interpretation (HRI) barcode parser."""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Dict, List

from .ai_schema import AI_REGISTRY, AISpec
from .check_digits import validate_gs1_number

GROUP_SEPARATOR = "\x1d"
HRI_PATTERN = re.compile(r"\((\d{2,4})\)([^()]+)")


class GS1ParseError(ValueError):
    """Raised when a GS1-128 payload fails structural or schema validation."""


@dataclass(frozen=True)
class ParsedElement:
    ai: str
    title: str
    value: str


def _validate_value(spec: AISpec, value: str) -> None:
    if not value:
        raise GS1ParseError(f"Empty value for AI ({spec.code})")
    if spec.fixed_length is not None and len(value) != spec.fixed_length:
        raise GS1ParseError(
            f"AI ({spec.code}) expects exact length {spec.fixed_length}, got {len(value)}"
        )
    if len(value) > spec.max_length:
        raise GS1ParseError(
            f"AI ({spec.code}) exceeds max length {spec.max_length}: {len(value)}"
        )
    if spec.numeric_only and not value.isdigit():
        raise GS1ParseError(f"AI ({spec.code}) must be numeric, got {value!r}")
    if spec.is_date:
        mm = int(value[2:4])
        dd = int(value[4:6])
        if not (1 <= mm <= 12) or not (0 <= dd <= 31):
            raise GS1ParseError(f"AI ({spec.code}) has invalid YYMMDD date: {value!r}")
    if spec.code in ("00", "01", "02", "410") and not validate_gs1_number(value):
        raise GS1ParseError(f"AI ({spec.code}) failed GS1 check digit: {value!r}")


def parse_hri(hri: str) -> List[ParsedElement]:
    """Parses parenthesized HRI string such as '(01)00012345678905(17)271231(10)LOT42'."""
    matches = HRI_PATTERN.findall(hri.strip())
    if not matches:
        raise GS1ParseError(f"No valid AI tokens found in HRI: {hri!r}")
    elements: List[ParsedElement] = []
    for ai, val in matches:
        spec = AI_REGISTRY.get(ai)
        if spec is None:
            raise GS1ParseError(f"Unknown AI ({ai})")
        _validate_value(spec, val)
        elements.append(ParsedElement(ai=ai, title=spec.title, value=val))
    return elements


def parse_raw_gs1(raw: str, separator: str = GROUP_SEPARATOR) -> List[ParsedElement]:
    """Parses raw GS1-128 scanner payload delimited by ASCII 29 (GS) for variable AIs."""
    data = raw.strip()
    if data.startswith("]C1") or data.startswith("]d2"):
        data = data[3:]
    idx = 0
    n = len(data)
    elements: List[ParsedElement] = []

    while idx < n:
        if data[idx] == separator:
            idx += 1
            continue
        spec = None
        for width in (3, 2):
            candidate = data[idx : idx + width]
            if candidate in AI_REGISTRY:
                spec = AI_REGISTRY[candidate]
                idx += width
                break
        if spec is None:
            raise GS1ParseError(f"Unrecognized AI prefix at position {idx}: {data[idx:idx+4]!r}")

        if spec.fixed_length is not None:
            val = data[idx : idx + spec.fixed_length]
            idx += spec.fixed_length
        else:
            sep_pos = data.find(separator, idx)
            if sep_pos == -1:
                val = data[idx:]
                idx = n
            else:
                val = data[idx:sep_pos]
                idx = sep_pos + 1

        _validate_value(spec, val)
        elements.append(ParsedElement(ai=spec.code, title=spec.title, value=val))

    return elements


def format_hri(elements: List[ParsedElement]) -> str:
    return "".join(f"({el.ai}){el.value}" for el in elements)


def to_dict(elements: List[ParsedElement]) -> Dict[str, str]:
    return {el.title: el.value for el in elements}
