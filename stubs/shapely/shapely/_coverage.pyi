from _typeshed import FloatInt
from typing import Literal, overload

import numpy as np

from ._enum import ParamEnum
from ._typing import Array1D, ArrayLike, ArrayLike1D, GeoArray, GeoArrayLikeSeq, OptGeoArrayLike
from .geometry import Polygon
from .lib import Geometry

__all__ = ["coverage_clean", "coverage_invalid_edges", "coverage_is_valid", "coverage_simplify"]

class CoverageCleanMergeStrategy(ParamEnum):
    longest_border = 0
    max_area = 1
    min_area = 2
    min_index = 3

def coverage_clean(
    geometry: OptGeoArrayLike,
    *,
    gap_width: float = 0.0,
    snapping_distance: float = -1,
    merge_strategy: Literal["longest_border", "max_area", "min_area", "min_index"] | int = "longest_border",
) -> Array1D[np.object_]: ...
def coverage_is_valid(geometry: OptGeoArrayLike, gap_width: FloatInt = 0.0, **kwargs) -> np.bool_: ...
def coverage_invalid_edges(geometry: OptGeoArrayLike, gap_width: FloatInt = 0.0, **kwargs) -> Array1D[np.object_]: ...

@overload
def coverage_simplify(geometry: Polygon, tolerance: ArrayLike[FloatInt], *, simplify_boundary: bool = True) -> Polygon: ...
@overload
def coverage_simplify(
    geometry: ArrayLike1D[Geometry], tolerance: ArrayLike1D[FloatInt] | FloatInt, *, simplify_boundary: bool = True
) -> Array1D[np.object_]: ...
@overload
def coverage_simplify(
    geometry: GeoArrayLikeSeq, tolerance: ArrayLike[FloatInt], *, simplify_boundary: bool = True
) -> GeoArray: ...
