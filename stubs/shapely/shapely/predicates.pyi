from _typeshed import FloatInt
from collections.abc import Sequence
from typing import Any, Literal, TypeGuard, overload
from typing_extensions import Unpack

import numpy as np
from numpy.typing import NDArray

from ._typing import Array1D, Array2D, ArrayLike, ArrayLike1D, ArrayLikeSeq, OptGeoArrayLike, OptGeoArrayLikeSeq, UFuncKwargs
from .geometry.base import BaseGeometry
from .lib import Geometry

__all__ = [
    "contains",
    "contains_properly",
    "contains_xy",
    "covered_by",
    "covers",
    "crosses",
    "disjoint",
    "dwithin",
    "equals",
    "equals_exact",
    "equals_identical",
    "has_m",
    "has_z",
    "intersects",
    "intersects_xy",
    "is_ccw",
    "is_closed",
    "is_empty",
    "is_geometry",
    "is_missing",
    "is_prepared",
    "is_ring",
    "is_simple",
    "is_valid",
    "is_valid_input",
    "is_valid_reason",
    "overlaps",
    "relate",
    "relate_pattern",
    "touches",
    "within",
]

@overload
def has_z(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def has_z(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def has_z(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def has_m(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def has_m(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def has_m(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def is_ccw(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def is_ccw(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def is_ccw(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def is_closed(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def is_closed(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def is_closed(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def is_empty(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def is_empty(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def is_empty(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def is_geometry(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> np.bool_[Literal[True]]: ...  # type: ignore[overload-overlap]
@overload
def is_geometry(geometry: None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_[Literal[False]]: ...
@overload
def is_geometry(geometry: ArrayLikeSeq[Any], **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...  # type: ignore[overload-overlap]
@overload
def is_geometry(geometry: object, **kwargs: Unpack[UFuncKwargs]) -> TypeGuard[BaseGeometry]: ...

@overload
def is_missing(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> np.bool_[Literal[False]]: ...  # type: ignore[overload-overlap]
@overload
def is_missing(geometry: None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_[Literal[True]]: ...
@overload
def is_missing(geometry: ArrayLikeSeq[Any], **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...  # type: ignore[overload-overlap]
@overload
def is_missing(geometry: object, **kwargs: Unpack[UFuncKwargs]) -> TypeGuard[None]: ...

@overload
def is_prepared(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def is_prepared(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def is_prepared(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def is_valid_input(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_[Literal[True]]: ...  # type: ignore[overload-overlap]
@overload
def is_valid_input(geometry: ArrayLikeSeq[Any], **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...  # type: ignore[overload-overlap]
@overload
def is_valid_input(geometry: object, **kwargs: Unpack[UFuncKwargs]) -> TypeGuard[BaseGeometry | None]: ...

@overload
def is_ring(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def is_ring(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def is_ring(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def is_simple(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def is_simple(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def is_simple(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def is_valid(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def is_valid(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def is_valid(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def is_valid_reason(geometry: None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def is_valid_reason(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> str: ...
@overload
def is_valid_reason(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def is_valid_reason(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.object_]: ...

@overload
def crosses(a: Geometry | None, b: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def crosses(
    a: ArrayLike1D[Geometry | None], b: ArrayLike1D[Geometry | None] | Geometry | None, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def crosses(a: Geometry | None, b: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def crosses(a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...
@overload
def crosses(a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def contains(a: Geometry | None, b: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def contains(
    a: ArrayLike1D[Geometry | None], b: ArrayLike1D[Geometry | None] | Geometry | None, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def contains(a: Geometry | None, b: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def contains(a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...
@overload
def contains(a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def contains_properly(a: Geometry | None, b: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def contains_properly(
    a: ArrayLike1D[Geometry | None], b: ArrayLike1D[Geometry | None] | Geometry | None, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def contains_properly(
    a: Geometry | None, b: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def contains_properly(a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...
@overload
def contains_properly(a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def covered_by(a: Geometry | None, b: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def covered_by(
    a: ArrayLike1D[Geometry | None], b: ArrayLike1D[Geometry | None] | Geometry | None, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def covered_by(a: Geometry | None, b: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def covered_by(a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...
@overload
def covered_by(a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def covers(a: Geometry | None, b: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def covers(
    a: ArrayLike1D[Geometry | None], b: ArrayLike1D[Geometry | None] | Geometry | None, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def covers(a: Geometry | None, b: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def covers(a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...
@overload
def covers(a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def disjoint(a: Geometry | None, b: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def disjoint(
    a: ArrayLike1D[Geometry | None], b: ArrayLike1D[Geometry | None] | Geometry | None, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def disjoint(a: Geometry | None, b: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def disjoint(a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...
@overload
def disjoint(a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def equals(a: Geometry | None, b: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def equals(
    a: ArrayLike1D[Geometry | None], b: ArrayLike1D[Geometry | None] | Geometry | None, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def equals(a: Geometry | None, b: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def equals(a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...
@overload
def equals(a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def intersects(a: Geometry | None, b: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def intersects(
    a: ArrayLike1D[Geometry | None], b: ArrayLike1D[Geometry | None] | Geometry | None, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def intersects(a: Geometry | None, b: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def intersects(a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...
@overload
def intersects(a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def overlaps(a: Geometry | None, b: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def overlaps(
    a: ArrayLike1D[Geometry | None], b: ArrayLike1D[Geometry | None] | Geometry | None, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def overlaps(a: Geometry | None, b: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def overlaps(a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...
@overload
def overlaps(a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def touches(a: Geometry | None, b: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def touches(
    a: ArrayLike1D[Geometry | None], b: ArrayLike1D[Geometry | None] | Geometry | None, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def touches(a: Geometry | None, b: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def touches(a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...
@overload
def touches(a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def within(a: Geometry | None, b: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def within(
    a: ArrayLike1D[Geometry | None], b: ArrayLike1D[Geometry | None] | Geometry | None, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def within(a: Geometry | None, b: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def within(a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...
@overload
def within(a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def equals_exact(
    a: Geometry | None, b: Geometry | None, tolerance: FloatInt = 0.0, *, normalize: bool = False, **kwargs: Unpack[UFuncKwargs]
) -> np.bool_: ...
@overload
def equals_exact(
    a: Geometry | None,
    b: Geometry | None,
    tolerance: ArrayLike1D[FloatInt],
    *,
    normalize: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.bool_]: ...
@overload
def equals_exact(
    a: ArrayLike1D[Geometry | None],
    b: ArrayLike1D[Geometry | None] | Geometry | None,
    tolerance: ArrayLike1D[FloatInt] | FloatInt = 0.0,
    *,
    normalize: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.bool_]: ...
@overload
def equals_exact(
    a: Geometry | None,
    b: ArrayLike1D[Geometry | None],
    tolerance: ArrayLike1D[FloatInt] | FloatInt = 0.0,
    *,
    normalize: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.bool_]: ...
@overload
def equals_exact(
    a: OptGeoArrayLike,
    b: OptGeoArrayLike,
    tolerance: ArrayLikeSeq[FloatInt],
    *,
    normalize: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> NDArray[np.bool_]: ...
@overload
def equals_exact(
    a: OptGeoArrayLikeSeq,
    b: OptGeoArrayLike,
    tolerance: ArrayLike[FloatInt] = 0.0,
    *,
    normalize: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> NDArray[np.bool_]: ...
@overload
def equals_exact(
    a: OptGeoArrayLike,
    b: OptGeoArrayLikeSeq,
    tolerance: ArrayLike[FloatInt] = 0.0,
    *,
    normalize: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> NDArray[np.bool_]: ...

@overload
def equals_identical(a: Geometry | None, b: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def equals_identical(
    a: ArrayLike1D[Geometry | None], b: ArrayLike1D[Geometry | None] | Geometry | None, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def equals_identical(a: Geometry | None, b: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.bool_]: ...
@overload
def equals_identical(a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...
@overload
def equals_identical(a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.bool_]: ...

@overload
def relate(a: Geometry | None, b: None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def relate(a: None, b: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def relate(a: Geometry, b: Geometry, **kwargs: Unpack[UFuncKwargs]) -> str: ...
@overload
def relate(
    a: ArrayLike1D[Geometry | None], b: ArrayLike1D[Geometry | None] | Geometry | None, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.object_]: ...
@overload
def relate(a: Geometry | None, b: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def relate(a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.object_]: ...
@overload
def relate(a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> NDArray[np.object_]: ...

@overload
def relate_pattern(a: Geometry | None, b: Geometry | None, pattern: str, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def relate_pattern(
    a: ArrayLike1D[Geometry | None],
    b: ArrayLike1D[Geometry | None] | Geometry | None,
    pattern: str,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.bool_]: ...
@overload
def relate_pattern(
    a: Geometry | None, b: ArrayLike1D[Geometry | None], pattern: str, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def relate_pattern(
    a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, pattern: str, **kwargs: Unpack[UFuncKwargs]
) -> NDArray[np.bool_]: ...
@overload
def relate_pattern(
    a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, pattern: str, **kwargs: Unpack[UFuncKwargs]
) -> NDArray[np.bool_]: ...

@overload
def dwithin(a: Geometry | None, b: Geometry | None, distance: FloatInt, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def dwithin(
    a: ArrayLike1D[Geometry | None],
    b: ArrayLike1D[Geometry | None] | Geometry | None,
    distance: FloatInt,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.bool_]: ...
@overload
def dwithin(
    a: Geometry | None, b: ArrayLike1D[Geometry | None], distance: FloatInt, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def dwithin(
    a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, distance: FloatInt, **kwargs: Unpack[UFuncKwargs]
) -> NDArray[np.bool_]: ...
@overload
def dwithin(
    a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, distance: FloatInt, **kwargs: Unpack[UFuncKwargs]
) -> NDArray[np.bool_]: ...

@overload
def contains_xy(geom: Geometry | None, x: FloatInt, y: FloatInt, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def contains_xy(
    geom: ArrayLike1D[Geometry | None],
    x: ArrayLike1D[FloatInt] | FloatInt,
    y: ArrayLike1D[FloatInt] | FloatInt,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.bool_]: ...
@overload
def contains_xy(
    geom: Geometry | None, x: ArrayLike1D[FloatInt], y: ArrayLike1D[FloatInt] | FloatInt, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def contains_xy(
    geom: Geometry | None, x: FloatInt, y: ArrayLike1D[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def contains_xy(
    geom: Geometry | None, x: Array2D[Any] | Sequence[Sequence[FloatInt]], y: None = None, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...  # x holds the (N, 2) coordinates
@overload
def contains_xy(
    geom: OptGeoArrayLike, x: ArrayLikeSeq[FloatInt], y: None = None, **kwargs: Unpack[UFuncKwargs]
) -> NDArray[np.bool_]: ...
@overload
def contains_xy(
    geom: Geometry | None, x: ArrayLike[FloatInt], y: ArrayLikeSeq[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> NDArray[np.bool_]: ...
@overload
def contains_xy(
    geom: Geometry | None, x: ArrayLikeSeq[FloatInt], y: ArrayLike[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> NDArray[np.bool_]: ...
@overload
def contains_xy(
    geom: OptGeoArrayLikeSeq, x: ArrayLike[FloatInt], y: ArrayLike[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> NDArray[np.bool_]: ...

@overload
def intersects_xy(geom: Geometry | None, x: FloatInt, y: FloatInt, **kwargs: Unpack[UFuncKwargs]) -> np.bool_: ...
@overload
def intersects_xy(
    geom: ArrayLike1D[Geometry | None],
    x: ArrayLike1D[FloatInt] | FloatInt,
    y: ArrayLike1D[FloatInt] | FloatInt,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.bool_]: ...
@overload
def intersects_xy(
    geom: Geometry | None, x: ArrayLike1D[FloatInt], y: ArrayLike1D[FloatInt] | FloatInt, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def intersects_xy(
    geom: Geometry | None, x: FloatInt, y: ArrayLike1D[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...
@overload
def intersects_xy(
    geom: Geometry | None, x: Array2D[Any] | Sequence[Sequence[FloatInt]], y: None = None, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.bool_]: ...  # x holds the (N, 2) coordinates
@overload
def intersects_xy(
    geom: OptGeoArrayLike, x: ArrayLikeSeq[FloatInt], y: None = None, **kwargs: Unpack[UFuncKwargs]
) -> NDArray[np.bool_]: ...
@overload
def intersects_xy(
    geom: Geometry | None, x: ArrayLike[FloatInt], y: ArrayLikeSeq[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> NDArray[np.bool_]: ...
@overload
def intersects_xy(
    geom: Geometry | None, x: ArrayLikeSeq[FloatInt], y: ArrayLike[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> NDArray[np.bool_]: ...
@overload
def intersects_xy(
    geom: OptGeoArrayLikeSeq, x: ArrayLike[FloatInt], y: ArrayLike[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> NDArray[np.bool_]: ...
