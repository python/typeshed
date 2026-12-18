from typing import NamedTuple, TypeAlias

_Quadruple: TypeAlias = tuple[float | int, float | int, float | int, float | int]

class BoundingBox(NamedTuple):
    left: float | int
    bottom: float | int
    right: float | int
    top: float | int

def disjoint_bounds(bounds1: BoundingBox | _Quadruple, bounds2: BoundingBox | _Quadruple) -> bool: ...
