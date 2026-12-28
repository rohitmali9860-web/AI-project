"""GS1 Application Identifier (AI) registry for fixed and variable-length fields."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Optional


@dataclass(frozen=True)
class AISpec:
    code: str
    title: str
    fixed_length: Optional[int] = None
    max_length: int = 20
    numeric_only: bool = False
    is_date: bool = False


AI_REGISTRY: Dict[str, AISpec] = {
    "00": AISpec("00", "SSCC", fixed_length=18, max_length=18, numeric_only=True),
    "01": AISpec("01", "GTIN", fixed_length=14, max_length=14, numeric_only=True),
    "02": AISpec("02", "CONTENT_GTIN", fixed_length=14, max_length=14, numeric_only=True),
    "10": AISpec("10", "BATCH_LOT", fixed_length=None, max_length=20),
    "11": AISpec("11", "PROD_DATE", fixed_length=6, max_length=6, numeric_only=True, is_date=True),
    "13": AISpec("13", "PACK_DATE", fixed_length=6, max_length=6, numeric_only=True, is_date=True),
    "15": AISpec("15", "BEST_BEFORE", fixed_length=6, max_length=6, numeric_only=True, is_date=True),
    "17": AISpec("17", "EXPIRY_DATE", fixed_length=6, max_length=6, numeric_only=True, is_date=True),
    "21": AISpec("21", "SERIAL", fixed_length=None, max_length=20),
    "30": AISpec("30", "VAR_COUNT", fixed_length=None, max_length=8, numeric_only=True),
    "37": AISpec("37", "ITEM_COUNT", fixed_length=None, max_length=8, numeric_only=True),
    "400": AISpec("400", "ORDER_NUMBER", fixed_length=None, max_length=30),
    "410": AISpec("410", "SHIP_TO_GLN", fixed_length=13, max_length=13, numeric_only=True),
    "420": AISpec("420", "SHIP_TO_POSTAL", fixed_length=None, max_length=20),
}
