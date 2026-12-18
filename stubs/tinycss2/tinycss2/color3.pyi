from collections.abc import Iterable
from typing import NamedTuple

from .ast import Node

class RGBA(NamedTuple):
    red: float | int
    green: float | int
    blue: float | int
    alpha: float | int

def parse_color(input: str | Iterable[Node]) -> str | RGBA | None: ...
