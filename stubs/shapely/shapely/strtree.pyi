from _typeshed import FloatInt, MaybeNone
from typing import Literal, SupportsIndex, TypeAlias, overload

import numpy as np
from numpy.typing import NDArray

from ._enum import ParamEnum
from ._typing import Array1D, Array2D, ArrayLike, GeoArrayLikeSeq, OptGeoArrayLike, OptGeoArrayLikeSeq
from .lib import Geometry

__all__ = ["STRtree"]

_BinaryPredicate: TypeAlias = Literal[
    "intersects", "within", "contains", "overlaps", "crosses", "touches", "covers", "covered_by", "contains_properly"
]

class BinaryPredicate(ParamEnum):
    intersects = 1
    within = 2
    contains = 3
    overlaps = 4
    crosses = 5
    touches = 6
    covers = 7
    covered_by = 8
    contains_properly = 9

class STRtree:
    def __init__(self, geoms: GeoArrayLikeSeq, node_capacity: SupportsIndex = 10) -> None: ...
    def __len__(self) -> int: ...
    @property
    def geometries(self) -> Array1D[np.object_]: ...

    # A scalar geometry gives the 1-D indices of the tree geometries, an array of geometries gives
    # the (2, n) indices of the (input, tree) pairs.
    @overload
    def query(self, geometry: Geometry | None, predicate: Literal["dwithin"], distance: FloatInt) -> Array1D[np.int64]: ...
    @overload
    def query(
        self, geometry: OptGeoArrayLikeSeq, predicate: Literal["dwithin"], distance: ArrayLike[FloatInt]
    ) -> Array2D[np.int64]: ...
    @overload
    def query(
        self, geometry: Geometry | None, predicate: _BinaryPredicate | None = None, distance: object = None
    ) -> Array1D[np.int64]: ...
    @overload
    def query(
        self, geometry: OptGeoArrayLikeSeq, predicate: _BinaryPredicate | None = None, distance: object = None
    ) -> Array2D[np.int64]: ...

    # nearest may return `None` if the tree is empty, use the "Any trick"
    @overload
    def nearest(self, geometry: Geometry) -> np.int64 | MaybeNone: ...
    @overload
    def nearest(self, geometry: GeoArrayLikeSeq) -> Array1D[np.int64] | MaybeNone: ...

    @overload  # return_distance=False
    def query_nearest(
        self,
        geometry: Geometry | None,
        max_distance: FloatInt | None = None,
        return_distance: Literal[False] = False,
        exclusive: bool = False,
        all_matches: bool = True,
    ) -> Array1D[np.int64]: ...
    @overload
    def query_nearest(
        self,
        geometry: OptGeoArrayLikeSeq,
        max_distance: FloatInt | None = None,
        return_distance: Literal[False] = False,
        exclusive: bool = False,
        all_matches: bool = True,
    ) -> Array2D[np.int64]: ...
    @overload  # return_distance=True keyword
    def query_nearest(
        self,
        geometry: Geometry | None,
        max_distance: FloatInt | None = None,
        *,
        return_distance: Literal[True],
        exclusive: bool = False,
        all_matches: bool = True,
    ) -> tuple[Array1D[np.int64], Array1D[np.float64]]: ...
    @overload
    def query_nearest(
        self,
        geometry: OptGeoArrayLikeSeq,
        max_distance: FloatInt | None = None,
        *,
        return_distance: Literal[True],
        exclusive: bool = False,
        all_matches: bool = True,
    ) -> tuple[Array2D[np.int64], Array1D[np.float64]]: ...
    @overload  # return_distance=True positional
    def query_nearest(
        self,
        geometry: Geometry | None,
        max_distance: FloatInt | None,
        return_distance: Literal[True],
        exclusive: bool = False,
        all_matches: bool = True,
    ) -> tuple[Array1D[np.int64], Array1D[np.float64]]: ...
    @overload
    def query_nearest(
        self,
        geometry: OptGeoArrayLikeSeq,
        max_distance: FloatInt | None,
        return_distance: Literal[True],
        exclusive: bool = False,
        all_matches: bool = True,
    ) -> tuple[Array2D[np.int64], Array1D[np.float64]]: ...
    @overload  # return_distance=bool fallback
    def query_nearest(
        self,
        geometry: OptGeoArrayLike,
        max_distance: FloatInt | None = None,
        return_distance: bool = False,
        exclusive: bool = False,
        all_matches: bool = True,
    ) -> NDArray[np.int64] | tuple[NDArray[np.int64], Array1D[np.float64]]: ...
