from collections.abc import Iterable
from typing import Literal, TypeAlias, overload
from typing_extensions import Self

from .._typing import ArrayLikeSeq
from .base import BaseGeometry
from .collection import GeometryCollection

__all__ = ["Point"]

_PointLike: TypeAlias = Point | Iterable[float | int] | ArrayLikeSeq[float | int]

class Point(BaseGeometry):
    __slots__: list[str] = []

    @overload  # no args: empty point
    def __new__(cls) -> Self: ...
    @overload  # one arg: (x, y[, z]) tuple or a Point instance
    def __new__(cls, coords: _PointLike, /) -> Self: ...
    @overload  # two args: (x, y) tuple
    def __new__(cls, x: float | int, y: float | int, /) -> Self: ...
    @overload  # three args: (x, y, z) tuple
    def __new__(cls, x: float | int, y: float | int, z: float | int, /) -> Self: ...

    @property
    def x(self) -> float: ...
    @property
    def y(self) -> float: ...
    @property
    def z(self) -> float: ...
    @property
    def m(self) -> float: ...
    def svg(self, scale_factor: float | int = 1.0, fill_color: str | None = None, opacity: float | int | None = None) -> str: ...  # type: ignore[override]
    # more precise base overrides
    @property
    def geom_type(self) -> Literal["Point"]: ...
    @property
    def boundary(self) -> GeometryCollection: ...  # empty geometry collection
    @property
    def convex_hull(self) -> Point: ...
    @property
    def envelope(self) -> Point: ...
    @property
    def oriented_envelope(self) -> Point: ...
    @property
    def minimum_rotated_rectangle(self) -> Point: ...
