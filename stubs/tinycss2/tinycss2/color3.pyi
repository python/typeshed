from typing import NamedTuple

from .ast import Node

class RGBA(NamedTuple):
    red: float | int
    green: float | int
    blue: float | int
    alpha: float | int

def parse_color(input: str | Node) -> str | RGBA | None: ...
