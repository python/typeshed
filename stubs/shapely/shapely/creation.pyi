from _typeshed import FloatInt
from collections.abc import Sequence
from typing import Any, Literal, SupportsIndex, TypeAlias, overload
from typing_extensions import Unpack

import numpy as np
from numpy.typing import NDArray

from ._enum import ParamEnum
from ._geometry import GeometryType
from ._typing import (
    Array1D,
    Array2D,
    Array3D,
    ArrayLike,
    ArrayLike1D,
    ArrayLike2D,
    ArrayLike3D,
    ArrayLikeSeq,
    GeoArray,
    OptGeoArrayLike,
    OptGeoArrayLikeSeq,
    UFuncKwargsNoOut,
)
from .geometry import GeometryCollection, LinearRing, LineString, MultiLineString, MultiPoint, MultiPolygon, Point, Polygon
from .lib import Geometry

__all__ = [
    "box",
    "destroy_prepared",
    "empty",
    "geometrycollections",
    "linearrings",
    "linestrings",
    "multilinestrings",
    "multipoints",
    "multipolygons",
    "points",
    "polygons",
    "prepare",
]

class HandleNaN(ParamEnum):
    allow = 0
    skip = 1
    error = 2

_HandleNaN: TypeAlias = Literal["allow", "skip", "error"] | HandleNaN
_Number: TypeAlias = np.floating[Any] | np.integer[Any]

@overload
def points(
    coords: FloatInt,
    y: FloatInt,
    z: FloatInt | None = None,
    indices: None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Point: ...
@overload
def points(
    coords: ArrayLike1D[FloatInt],  # a single coordinate: (x, y[, z])
    y: None = None,
    z: None = None,
    indices: None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Point: ...
@overload
def points(
    coords: ArrayLike2D[FloatInt],  # the last axis holds the coordinates
    y: None = None,
    z: None = None,
    indices: ArrayLikeSeq[int] | None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def points(
    coords: ArrayLike1D[FloatInt],  # acts as (x1, x2, ...)
    y: ArrayLike1D[FloatInt] | FloatInt,
    z: ArrayLike1D[FloatInt] | FloatInt | None = None,
    indices: ArrayLikeSeq[int] | None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def points(
    coords: FloatInt,
    y: ArrayLike1D[FloatInt],
    z: ArrayLike1D[FloatInt] | FloatInt | None = None,
    indices: ArrayLikeSeq[int] | None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def points(
    coords: ArrayLikeSeq[FloatInt],
    y: ArrayLikeSeq[FloatInt] | None = None,
    z: ArrayLikeSeq[FloatInt] | None = None,
    *,
    indices: ArrayLikeSeq[int],
    handle_nan: _HandleNaN = ...,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def points(
    coords: ArrayLike[FloatInt],
    y: ArrayLike[FloatInt],
    z: ArrayLike[FloatInt] | None = None,
    indices: ArrayLikeSeq[int] | None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Point | GeoArray: ...
@overload
def points(
    coords: ArrayLikeSeq[FloatInt],
    y: ArrayLike[FloatInt] | None = None,
    z: ArrayLike[FloatInt] | None = None,
    indices: ArrayLikeSeq[int] | None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Point | GeoArray: ...

@overload
def linestrings(
    coords: ArrayLike1D[FloatInt],  # acts as (x1, x2, ...)
    y: ArrayLike1D[FloatInt],
    z: ArrayLike1D[FloatInt] | None = None,
    indices: None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> LineString: ...
@overload
def linestrings(
    coords: ArrayLike2D[FloatInt],  # acts as (x1, y1[, z1]), (x2, y2[, z2]), ...
    y: None = None,
    z: None = None,
    indices: None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> LineString: ...
@overload
def linestrings(
    coords: ArrayLike3D[FloatInt],  # the last two axes hold the coordinates
    y: None = None,
    z: None = None,
    indices: ArrayLikeSeq[int] | None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def linestrings(
    coords: ArrayLike2D[FloatInt],  # acts as x
    y: ArrayLike2D[FloatInt],
    z: ArrayLike2D[FloatInt] | None = None,
    indices: None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def linestrings(
    coords: ArrayLikeSeq[FloatInt],
    y: ArrayLikeSeq[FloatInt] | None = None,
    z: ArrayLikeSeq[FloatInt] | None = None,
    *,
    indices: ArrayLikeSeq[int],
    handle_nan: _HandleNaN = ...,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def linestrings(
    coords: ArrayLikeSeq[FloatInt],
    y: ArrayLikeSeq[FloatInt] | None = None,
    z: ArrayLikeSeq[FloatInt] | None = None,
    indices: ArrayLikeSeq[int] | None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> LineString | GeoArray: ...

@overload
def linearrings(
    coords: ArrayLike1D[FloatInt],  # acts as (x1, x2, ...)
    y: ArrayLike1D[FloatInt],
    z: ArrayLike1D[FloatInt] | None = None,
    indices: None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> LinearRing: ...
@overload
def linearrings(
    coords: ArrayLike2D[FloatInt],  # acts as (x1, y1[, z1]), (x2, y2[, z2]), ...
    y: None = None,
    z: None = None,
    indices: None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> LinearRing: ...
@overload
def linearrings(
    coords: ArrayLike3D[FloatInt],  # the last two axes hold the coordinates
    y: None = None,
    z: None = None,
    indices: ArrayLikeSeq[int] | None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def linearrings(
    coords: ArrayLike2D[FloatInt],  # acts as x
    y: ArrayLike2D[FloatInt],
    z: ArrayLike2D[FloatInt] | None = None,
    indices: None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def linearrings(
    coords: ArrayLikeSeq[FloatInt],
    y: ArrayLikeSeq[FloatInt] | None = None,
    z: ArrayLikeSeq[FloatInt] | None = None,
    *,
    indices: ArrayLikeSeq[int],
    handle_nan: _HandleNaN = ...,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def linearrings(
    coords: ArrayLikeSeq[FloatInt],
    y: ArrayLikeSeq[FloatInt] | None = None,
    z: ArrayLikeSeq[FloatInt] | None = None,
    indices: ArrayLikeSeq[int] | None = None,
    *,
    handle_nan: _HandleNaN = ...,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> LinearRing | GeoArray: ...

@overload
def polygons(
    geometries: LinearRing | Sequence[Sequence[FloatInt]] | Array2D[_Number] | None,
    holes: ArrayLikeSeq[FloatInt] | OptGeoArrayLikeSeq | None = None,
    indices: None = None,
    *,
    out: None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Polygon: ...
@overload
def polygons(
    geometries: Sequence[LinearRing | Sequence[Sequence[FloatInt]] | None] | Array3D[_Number],
    holes: ArrayLikeSeq[FloatInt] | OptGeoArrayLikeSeq | None = None,
    indices: ArrayLikeSeq[int] | None = None,
    *,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def polygons(
    geometries: ArrayLikeSeq[FloatInt] | OptGeoArrayLikeSeq,
    holes: ArrayLikeSeq[FloatInt] | OptGeoArrayLikeSeq | None = None,
    *,
    indices: ArrayLikeSeq[int],
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def polygons(
    geometries: ArrayLikeSeq[FloatInt] | OptGeoArrayLikeSeq,
    holes: ArrayLikeSeq[FloatInt] | OptGeoArrayLikeSeq | None = None,
    indices: ArrayLikeSeq[int] | None = None,
    *,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Polygon | GeoArray: ...

@overload
def box(
    xmin: FloatInt, ymin: FloatInt, xmax: FloatInt, ymax: FloatInt, ccw: bool = True, **kwargs: Unpack[UFuncKwargsNoOut]
) -> Polygon: ...
@overload
def box(
    xmin: ArrayLike1D[FloatInt],
    ymin: ArrayLike1D[FloatInt] | FloatInt,
    xmax: ArrayLike1D[FloatInt] | FloatInt,
    ymax: ArrayLike1D[FloatInt] | FloatInt,
    ccw: bool = True,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def box(
    xmin: FloatInt,
    ymin: ArrayLike1D[FloatInt],
    xmax: ArrayLike1D[FloatInt] | FloatInt,
    ymax: ArrayLike1D[FloatInt] | FloatInt,
    ccw: bool = True,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def box(
    xmin: FloatInt,
    ymin: FloatInt,
    xmax: ArrayLike1D[FloatInt],
    ymax: ArrayLike1D[FloatInt] | FloatInt,
    ccw: bool = True,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def box(
    xmin: FloatInt,
    ymin: FloatInt,
    xmax: FloatInt,
    ymax: ArrayLike1D[FloatInt],
    ccw: bool = True,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def box(
    xmin: ArrayLikeSeq[FloatInt],
    ymin: ArrayLikeSeq[FloatInt],
    xmax: ArrayLikeSeq[FloatInt],
    ymax: ArrayLikeSeq[FloatInt],
    ccw: bool = True,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> GeoArray: ...

@overload
def multipoints(
    geometries: ArrayLike1D[Point | Sequence[FloatInt] | None],
    indices: None = None,
    *,
    out: None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> MultiPoint: ...
@overload
def multipoints(
    geometries: ArrayLike2D[Point | Sequence[FloatInt] | None],
    indices: ArrayLikeSeq[int] | None = None,
    *,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def multipoints(
    geometries: Array2D[_Number],  # the (N, 2|3) coordinates of the points
    indices: None = None,
    *,
    out: None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> MultiPoint: ...
@overload
def multipoints(
    geometries: Array3D[_Number],
    indices: None = None,
    *,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def multipoints(
    geometries: OptGeoArrayLikeSeq,
    *,
    indices: ArrayLikeSeq[int],
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def multipoints(
    geometries: OptGeoArrayLikeSeq,
    indices: ArrayLikeSeq[int] | None = None,
    *,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> MultiPoint | GeoArray: ...

@overload
def multilinestrings(
    geometries: ArrayLike1D[LineString | Sequence[Sequence[FloatInt]] | None],
    indices: None = None,
    *,
    out: None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> MultiLineString: ...
@overload
def multilinestrings(
    geometries: ArrayLike2D[LineString | Sequence[Sequence[FloatInt]] | None],
    indices: ArrayLikeSeq[int] | None = None,
    *,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def multilinestrings(
    geometries: OptGeoArrayLikeSeq,
    *,
    indices: ArrayLikeSeq[int],
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def multilinestrings(
    geometries: OptGeoArrayLikeSeq,
    indices: ArrayLikeSeq[int] | None = None,
    *,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> MultiLineString | GeoArray: ...

@overload
def multipolygons(
    geometries: ArrayLike1D[Polygon | Sequence[Sequence[FloatInt]] | None],
    indices: None = None,
    *,
    out: None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> MultiPolygon: ...
@overload
def multipolygons(
    geometries: ArrayLike2D[Polygon | Sequence[Sequence[FloatInt]] | None],
    indices: ArrayLikeSeq[int] | None = None,
    *,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def multipolygons(
    geometries: OptGeoArrayLikeSeq,
    *,
    indices: ArrayLikeSeq[int],
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def multipolygons(
    geometries: OptGeoArrayLikeSeq,
    indices: ArrayLikeSeq[int] | None = None,
    *,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> MultiPolygon | GeoArray: ...

@overload
def geometrycollections(
    geometries: ArrayLike1D[Geometry | None], indices: None = None, out: None = None, **kwargs: Unpack[UFuncKwargsNoOut]
) -> GeometryCollection: ...
@overload
def geometrycollections(
    geometries: ArrayLike2D[Geometry | None],
    indices: ArrayLikeSeq[int] | None = None,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def geometrycollections(
    geometries: OptGeoArrayLikeSeq,
    *,
    indices: ArrayLikeSeq[int],
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> Array1D[np.object_]: ...
@overload
def geometrycollections(
    geometries: OptGeoArrayLikeSeq,
    indices: ArrayLikeSeq[int] | None = None,
    out: NDArray[np.object_] | None = None,
    **kwargs: Unpack[UFuncKwargsNoOut],
) -> GeometryCollection | GeoArray: ...

@overload
def prepare(geometry: OptGeoArrayLike, *, out: None = None, **kwargs: Unpack[UFuncKwargsNoOut]) -> np.bool_: ...
@overload
def prepare(
    geometry: OptGeoArrayLike, *, out: NDArray[np.object_] | None = None, **kwargs: Unpack[UFuncKwargsNoOut]
) -> np.bool_: ...

@overload
def destroy_prepared(geometry: OptGeoArrayLike, *, out: None = None, **kwargs: Unpack[UFuncKwargsNoOut]) -> np.bool_: ...
@overload
def destroy_prepared(
    geometry: OptGeoArrayLike, *, out: NDArray[np.object_] | None = None, **kwargs: Unpack[UFuncKwargsNoOut]
) -> np.bool_: ...

@overload
def empty(
    shape: SupportsIndex, geom_type: GeometryType | int | None = None, order: Literal["C", "F"] = "C"
) -> Array1D[np.object_]: ...
@overload
def empty(
    shape: SupportsIndex | Sequence[SupportsIndex], geom_type: GeometryType | int | None = None, order: Literal["C", "F"] = "C"
) -> NDArray[np.object_]: ...
