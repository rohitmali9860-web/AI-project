"""GS1 Barcode Studio: Zero-dependency GTIN/SSCC check digits, GS1-128 parser, ZPL II builder & QC auditor."""
from .ai_schema import AI_REGISTRY, AISpec
from .check_digits import (
    compute_code128b_checksum,
    compute_gs1_check_digit,
    normalize_to_gtin14,
    validate_gs1_number,
)
from .parser import GROUP_SEPARATOR, GS1ParseError, ParsedElement, format_hri, parse_hri, parse_raw_gs1, to_dict
from .validator import QCAuditResult, audit_gs1_payload, audit_zpl_label
from .zpl_builder import LabelSpec, ZPLBuilder

__version__ = "1.0.0"
__all__ = [
    "AI_REGISTRY",
    "AISpec",
    "GROUP_SEPARATOR",
    "GS1ParseError",
    "LabelSpec",
    "ParsedElement",
    "QCAuditResult",
    "ZPLBuilder",
    "audit_gs1_payload",
    "audit_zpl_label",
    "compute_code128b_checksum",
    "compute_gs1_check_digit",
    "format_hri",
    "normalize_to_gtin14",
    "parse_hri",
    "parse_raw_gs1",
    "to_dict",
    "validate_gs1_number",
]
