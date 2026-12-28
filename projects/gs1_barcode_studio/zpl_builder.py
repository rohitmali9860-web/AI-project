"""Zebra ZPL II label builder for GS1-128 shipping and product labels."""
from __future__ import annotations

from dataclasses import dataclass
from typing import List

from .parser import ParsedElement, format_hri


@dataclass(frozen=True)
class LabelSpec:
    width_dots: int = 812
    height_dots: int = 1218
    dpi: int = 203
    title: str = "GS1 SHIPPING LABEL"


class ZPLBuilder:
    """Constructs clean, deterministic Zebra ZPL II label scripts."""

    def __init__(self, spec: LabelSpec = LabelSpec()) -> None:
        self.spec = spec
        self._commands: List[str] = [
            "^XA",
            f"^PW{spec.width_dots}",
            f"^LL{spec.height_dots}",
            "^LH0,0",
        ]

    def add_header(self, text: str) -> "ZPLBuilder":
        self._commands.append("^FO30,30^A0N,42,42^FD" + text + "^FS")
        self._commands.append(f"^FO30,85^GB{self.spec.width_dots - 60},3,3^FS")
        return self

    def add_text(self, x: int, y: int, text: str, size: int = 28) -> "ZPLBuilder":
        self._commands.append(f"^FO{x},{y}^A0N,{size},{size}^FD{text}^FS")
        return self

    def add_gs1_128(self, x: int, y: int, elements: List[ParsedElement], height: int = 120) -> "ZPLBuilder":
        payload = "".join(f"{el.ai}{el.value}" for el in elements)
        hri = format_hri(elements)
        self._commands.append(f"^FO{x},{y}^BY2,3,{height}^BCN,{height},N,N,N^FD>;>8{payload}^FS")
        self._commands.append(f"^FO{x},{y + height + 12}^A0N,24,24^FD{hri}^FS")
        return self

    def add_gs1_datamatrix(self, x: int, y: int, elements: List[ParsedElement], module_size: int = 6) -> "ZPLBuilder":
        payload = "_1" + "".join(f"{el.ai}{el.value}" for el in elements)
        self._commands.append(f"^FO{x},{y}^BXN,{module_size},200,,,,,_^FH_^FD{payload}^FS")
        return self

    def build(self) -> str:
        return "\n".join(self._commands + ["^XZ"])
