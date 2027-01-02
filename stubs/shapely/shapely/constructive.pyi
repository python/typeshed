from _typeshed import FloatInt, MaybeNone
from typing import Literal, SupportsIndex, overload
from typing_extensions import Unpack

import numpy as np

from ._enum import ParamEnum
from ._typing import (
    Array1D,
    ArrayLike,
    ArrayLike1D,
    ArrayLike2D,
    ArrayLikeSeq,
    GeoArray,
    OptGeoArrayLike,
    OptGeoArrayLikeSeq,
    OptGeoT,
    UFuncKwargs,
)
from .geometry import GeometryCollection, LineString, MultiLineString, MultiPoint, MultiPolygon, Point, Polygon
from .geometry.base import BaseGeometry, BaseMultipartGeometry
from .lib import Geometry

__all__ = [
    "BufferCapStyle",
    "BufferJoinStyle",
    "boundary",
    "buffer",
    "build_area",
    "centroid",
    "clip_by_rect",
    "concave_hull",
    "constrained_delaunay_triangles",
    "convex_hull",
    "delaunay_triangles",
    "envelope",
    "extract_unique_points",
    "make_valid",
    "maximum_inscribed_circle",
    "minimum_bounding_circle",
    "minimum_clearance_line",
    "minimum_rotated_rectangle",
    "minimum_width",
    "node",
    "normalize",
    "offset_curve",
    "orient_polygons",
    "oriented_envelope",
    "point_on_surface",
    "polygonize",
    "polygonize_full",
    "remove_repeated_points",
    "reverse",
    "segmentize",
    "simplify",
    "snap",
    "split",
    "voronoi_polygons",
]

class BufferCapStyle(ParamEnum):
    round = 1
    flat = 2
    square = 3

class BufferJoinStyle(ParamEnum):
    round = 1
    mitre = 2
    bevel = 3

@overload
def boundary(geometry: Point | MultiPoint, **kwargs: Unpack[UFuncKwargs]) -> GeometryCollection: ...
@overload
def boundary(geometry: LineString | MultiLineString, **kwargs: Unpack[UFuncKwargs]) -> MultiPoint: ...
@overload
def boundary(geometry: Polygon | MultiPolygon, **kwargs: Unpack[UFuncKwargs]) -> MultiLineString: ...
@overload
def boundary(geometry: GeometryCollection | None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def boundary(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> BaseMultipartGeometry | MaybeNone: ...
@overload
def boundary(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def boundary(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...

@overload
def buffer(
    geometry: Geometry,
    distance: FloatInt,
    quad_segs: int = 8,
    cap_style: BufferJoinStyle | Literal["round", "square", "flat"] = "round",
    join_style: BufferJoinStyle | Literal["round", "mitre", "bevel"] = "round",
    mitre_limit: FloatInt = 5.0,
    single_sided: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> Polygon | MultiPolygon: ...
@overload
def buffer(
    geometry: None,
    distance: FloatInt,
    quad_segs: int = 8,
    cap_style: BufferJoinStyle | Literal["round", "square", "flat"] = "round",
    join_style: BufferJoinStyle | Literal["round", "mitre", "bevel"] = "round",
    mitre_limit: FloatInt = 5.0,
    single_sided: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> None: ...
@overload
def buffer(
    geometry: Geometry | None,
    distance: FloatInt,
    quad_segs: int = 8,
    cap_style: BufferJoinStyle | Literal["round", "square", "flat"] = "round",
    join_style: BufferJoinStyle | Literal["round", "mitre", "bevel"] = "round",
    mitre_limit: FloatInt = 5.0,
    single_sided: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> Polygon | MultiPolygon | None: ...
@overload
def buffer(
    geometry: Geometry | None,
    distance: ArrayLike1D[FloatInt],
    quad_segs: int = 8,
    cap_style: BufferJoinStyle | Literal["round", "square", "flat"] = "round",
    join_style: BufferJoinStyle | Literal["round", "mitre", "bevel"] = "round",
    mitre_limit: FloatInt = 5.0,
    single_sided: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def buffer(
    geometry: ArrayLike1D[Geometry | None],
    distance: ArrayLike1D[FloatInt] | FloatInt,
    quad_segs: int = 8,
    cap_style: BufferJoinStyle | Literal["round", "square", "flat"] = "round",
    join_style: BufferJoinStyle | Literal["round", "mitre", "bevel"] = "round",
    mitre_limit: FloatInt = 5.0,
    single_sided: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def buffer(
    geometry: OptGeoArrayLike,
    distance: ArrayLikeSeq[FloatInt],
    quad_segs: int = 8,
    cap_style: BufferJoinStyle | Literal["round", "square", "flat"] = "round",
    join_style: BufferJoinStyle | Literal["round", "mitre", "bevel"] = "round",
    mitre_limit: FloatInt = 5.0,
    single_sided: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...
@overload
def buffer(
    geometry: OptGeoArrayLikeSeq,
    distance: ArrayLike[FloatInt],
    quad_segs: int = 8,
    cap_style: BufferJoinStyle | Literal["round", "square", "flat"] = "round",
    join_style: BufferJoinStyle | Literal["round", "mitre", "bevel"] = "round",
    mitre_limit: FloatInt = 5.0,
    single_sided: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...

@overload
def offset_curve(
    geometry: Geometry,
    distance: FloatInt,
    quad_segs: SupportsIndex = 8,
    join_style: BufferJoinStyle | Literal["round", "mitre", "bevel"] = "round",
    mitre_limit: FloatInt = 5.0,
    **kwargs: Unpack[UFuncKwargs],
) -> LineString | MultiLineString: ...
@overload
def offset_curve(
    geometry: None,
    distance: FloatInt,
    quad_segs: SupportsIndex = 8,
    join_style: BufferJoinStyle | Literal["round", "mitre", "bevel"] = "round",
    mitre_limit: FloatInt = 5.0,
    **kwargs: Unpack[UFuncKwargs],
) -> None: ...
@overload
def offset_curve(
    geometry: Geometry | None,
    distance: FloatInt,
    quad_segs: SupportsIndex = 8,
    join_style: BufferJoinStyle | Literal["round", "mitre", "bevel"] = "round",
    mitre_limit: FloatInt = 5.0,
    **kwargs: Unpack[UFuncKwargs],
) -> LineString | MultiLineString | None: ...
@overload
def offset_curve(
    geometry: Geometry | None,
    distance: ArrayLike1D[FloatInt],
    quad_segs: SupportsIndex = 8,
    join_style: BufferJoinStyle | Literal["round", "mitre", "bevel"] = "round",
    mitre_limit: FloatInt = 5.0,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def offset_curve(
    geometry: ArrayLike1D[Geometry | None],
    distance: ArrayLike1D[FloatInt] | FloatInt,
    quad_segs: SupportsIndex = 8,
    join_style: BufferJoinStyle | Literal["round", "mitre", "bevel"] = "round",
    mitre_limit: FloatInt = 5.0,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def offset_curve(
    geometry: OptGeoArrayLike,
    distance: ArrayLikeSeq[FloatInt],
    quad_segs: SupportsIndex = 8,
    join_style: BufferJoinStyle | Literal["round", "mitre", "bevel"] = "round",
    mitre_limit: FloatInt = 5.0,
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...
@overload
def offset_curve(
    geometry: OptGeoArrayLikeSeq,
    distance: ArrayLike[FloatInt],
    quad_segs: SupportsIndex = 8,
    join_style: BufferJoinStyle | Literal["round", "mitre", "bevel"] = "round",
    mitre_limit: FloatInt = 5.0,
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...

@overload
def centroid(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> Point: ...
@overload
def centroid(geometry: None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def centroid(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> Point | None: ...
@overload
def centroid(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def centroid(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...

@overload
def clip_by_rect(
    geometry: Geometry, xmin: FloatInt, ymin: FloatInt, xmax: FloatInt, ymax: FloatInt, **kwargs: Unpack[UFuncKwargs]
) -> BaseGeometry: ...
@overload
def clip_by_rect(
    geometry: None, xmin: FloatInt, ymin: FloatInt, xmax: FloatInt, ymax: FloatInt, **kwargs: Unpack[UFuncKwargs]
) -> None: ...
@overload
def clip_by_rect(
    geometry: Geometry | None, xmin: FloatInt, ymin: FloatInt, xmax: FloatInt, ymax: FloatInt, **kwargs: Unpack[UFuncKwargs]
) -> BaseGeometry | None: ...
@overload
def clip_by_rect(
    geometry: ArrayLike1D[Geometry | None],
    xmin: FloatInt,
    ymin: FloatInt,
    xmax: FloatInt,
    ymax: FloatInt,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def clip_by_rect(
    geometry: OptGeoArrayLikeSeq, xmin: FloatInt, ymin: FloatInt, xmax: FloatInt, ymax: FloatInt, **kwargs: Unpack[UFuncKwargs]
) -> GeoArray: ...

@overload
def concave_hull(
    geometry: Geometry, ratio: FloatInt = 0.0, allow_holes: bool = False, **kwargs: Unpack[UFuncKwargs]
) -> BaseGeometry: ...
@overload
def concave_hull(geometry: None, ratio: FloatInt = 0.0, allow_holes: bool = False, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def concave_hull(
    geometry: Geometry | None, ratio: FloatInt = 0.0, allow_holes: bool = False, **kwargs: Unpack[UFuncKwargs]
) -> BaseGeometry | None: ...
@overload
def concave_hull(
    geometry: ArrayLike1D[Geometry | None], ratio: FloatInt = 0.0, allow_holes: bool = False, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.object_]: ...
@overload
def concave_hull(
    geometry: OptGeoArrayLikeSeq, ratio: FloatInt = 0.0, allow_holes: bool = False, **kwargs: Unpack[UFuncKwargs]
) -> GeoArray: ...

@overload
def convex_hull(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> BaseGeometry: ...
@overload
def convex_hull(geometry: None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def convex_hull(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> BaseGeometry | None: ...
@overload
def convex_hull(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def convex_hull(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...

@overload
def delaunay_triangles(
    geometry: Geometry, tolerance: FloatInt = 0.0, only_edges: Literal[False] = False, **kwargs: Unpack[UFuncKwargs]
) -> GeometryCollection: ...
@overload
def delaunay_triangles(
    geometry: Geometry, tolerance: FloatInt, only_edges: Literal[True], **kwargs: Unpack[UFuncKwargs]
) -> MultiLineString: ...
@overload
def delaunay_triangles(
    geometry: Geometry, tolerance: FloatInt = 0.0, *, only_edges: Literal[True], **kwargs: Unpack[UFuncKwargs]
) -> MultiLineString: ...
@overload
def delaunay_triangles(
    geometry: Geometry, tolerance: FloatInt = 0.0, only_edges: bool = False, **kwargs: Unpack[UFuncKwargs]
) -> GeometryCollection | MultiLineString: ...
@overload
def delaunay_triangles(
    geometry: None, tolerance: FloatInt = 0.0, only_edges: bool = False, **kwargs: Unpack[UFuncKwargs]
) -> None: ...
@overload
def delaunay_triangles(
    geometry: Geometry | None, tolerance: FloatInt = 0.0, only_edges: bool = False, **kwargs: Unpack[UFuncKwargs]
) -> GeometryCollection | MultiLineString | None: ...
@overload
def delaunay_triangles(
    geometry: Geometry | None, tolerance: FloatInt, only_edges: ArrayLike1D[bool], **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.object_]: ...
@overload
def delaunay_triangles(
    geometry: Geometry | None,
    tolerance: ArrayLike1D[FloatInt],
    only_edges: ArrayLike1D[bool] | bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def delaunay_triangles(
    geometry: ArrayLike1D[Geometry | None],
    tolerance: ArrayLike1D[FloatInt] | FloatInt = 0.0,
    only_edges: ArrayLike1D[bool] | bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def delaunay_triangles(
    geometry: OptGeoArrayLike, tolerance: ArrayLike[FloatInt], only_edges: ArrayLikeSeq[bool], **kwargs: Unpack[UFuncKwargs]
) -> GeoArray: ...
@overload
def delaunay_triangles(
    geometry: OptGeoArrayLike,
    tolerance: ArrayLike[FloatInt] = 0.0,
    *,
    only_edges: ArrayLikeSeq[bool],
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...
@overload
def delaunay_triangles(
    geometry: OptGeoArrayLike,
    tolerance: ArrayLikeSeq[FloatInt],
    only_edges: ArrayLike[bool] = False,
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...
@overload
def delaunay_triangles(
    geometry: OptGeoArrayLikeSeq,
    tolerance: ArrayLike[FloatInt] = 0.0,
    only_edges: ArrayLike[bool] = False,
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...

@overload
def constrained_delaunay_triangles(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> GeometryCollection: ...  # type: ignore[overload-overlap]
@overload
def constrained_delaunay_triangles(geometry: None, **kwargs: Unpack[UFuncKwargs]) -> None: ...  # type: ignore[overload-overlap]
@overload
def constrained_delaunay_triangles(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> GeometryCollection | None: ...  # type: ignore[overload-overlap]
@overload
def constrained_delaunay_triangles(
    geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.object_]: ...
@overload
def constrained_delaunay_triangles(geometry: OptGeoArrayLikeSeq | OptGeoArrayLike, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...

@overload
def envelope(geometry: Point, **kwargs: Unpack[UFuncKwargs]) -> Point: ...
@overload
def envelope(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> BaseGeometry: ...
@overload
def envelope(geometry: None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def envelope(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> BaseGeometry | None: ...
@overload
def envelope(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def envelope(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...

@overload
def extract_unique_points(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> MultiPoint: ...
@overload
def extract_unique_points(geometry: None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def extract_unique_points(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> MultiPoint | None: ...
@overload
def extract_unique_points(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def extract_unique_points(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...

@overload
def build_area(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> BaseGeometry: ...
@overload
def build_area(geometry: None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def build_area(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> BaseGeometry | None: ...
@overload
def build_area(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def build_area(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...

# make_valid with `method="linework"` only accepts `keep_collapsed=True`
@overload
def make_valid(
    geometry: Geometry,
    *,
    method: Literal["linework"] = "linework",
    keep_collapsed: Literal[True] = True,
    **kwargs: Unpack[UFuncKwargs],
) -> BaseGeometry: ...
@overload
def make_valid(
    geometry: None,
    *,
    method: Literal["linework"] = "linework",
    keep_collapsed: Literal[True] = True,
    **kwargs: Unpack[UFuncKwargs],
) -> None: ...
@overload
def make_valid(
    geometry: Geometry | None,
    *,
    method: Literal["linework"] = "linework",
    keep_collapsed: Literal[True] = True,
    **kwargs: Unpack[UFuncKwargs],
) -> BaseGeometry | None: ...
@overload
def make_valid(
    geometry: ArrayLike1D[Geometry | None],
    *,
    method: Literal["linework"] = "linework",
    keep_collapsed: Literal[True] = True,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def make_valid(
    geometry: ArrayLike1D[Geometry | None],
    *,
    method: Literal["structure"],
    keep_collapsed: bool = True,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def make_valid(
    geometry: OptGeoArrayLikeSeq,
    *,
    method: Literal["linework"] = "linework",
    keep_collapsed: Literal[True] = True,
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...
@overload
def make_valid(
    geometry: Geometry, *, method: Literal["structure"], keep_collapsed: bool = True, **kwargs: Unpack[UFuncKwargs]
) -> BaseGeometry: ...
@overload
def make_valid(
    geometry: None, *, method: Literal["structure"], keep_collapsed: bool = True, **kwargs: Unpack[UFuncKwargs]
) -> None: ...
@overload
def make_valid(
    geometry: Geometry | None, *, method: Literal["structure"], keep_collapsed: bool = True, **kwargs: Unpack[UFuncKwargs]
) -> BaseGeometry | None: ...
@overload
def make_valid(
    geometry: OptGeoArrayLikeSeq, *, method: Literal["structure"], keep_collapsed: bool = True, **kwargs: Unpack[UFuncKwargs]
) -> GeoArray: ...

@overload
def minimum_clearance_line(geometry: Point, **kwargs: Unpack[UFuncKwargs]) -> Point: ...
@overload
def minimum_clearance_line(geometry: LineString | Polygon | BaseMultipartGeometry, **kwargs: Unpack[UFuncKwargs]) -> Polygon: ...
@overload
def minimum_clearance_line(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> Polygon | Point: ...
@overload
def minimum_clearance_line(geometry: None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def minimum_clearance_line(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> Polygon | Point | None: ...
@overload
def minimum_clearance_line(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def minimum_clearance_line(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...

@overload
def normalize(geometry: OptGeoT, **kwargs: Unpack[UFuncKwargs]) -> OptGeoT: ...
@overload
def normalize(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def normalize(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...

@overload
def point_on_surface(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> Point: ...
@overload
def point_on_surface(geometry: None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def point_on_surface(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> Point | None: ...
@overload
def point_on_surface(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def point_on_surface(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...

@overload
def node(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> MultiLineString: ...
@overload
def node(geometry: None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def node(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> MultiLineString | None: ...
@overload
def node(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def node(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...

@overload
def polygonize(geometries: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> GeometryCollection: ...
@overload
def polygonize(geometries: ArrayLike2D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def polygonize(geometries: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeometryCollection | GeoArray: ...

@overload
def polygonize_full(
    geometries: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]
) -> tuple[GeometryCollection, GeometryCollection, GeometryCollection, GeometryCollection]: ...
@overload
def polygonize_full(
    geometries: ArrayLike2D[Geometry | None], **kwargs: Unpack[UFuncKwargs]
) -> tuple[Array1D[np.object_], Array1D[np.object_], Array1D[np.object_], Array1D[np.object_]]: ...
@overload
def polygonize_full(
    geometries: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]
) -> (
    tuple[GeometryCollection, GeometryCollection, GeometryCollection, GeometryCollection]
    | tuple[GeoArray, GeoArray, GeoArray, GeoArray]
): ...

@overload
def remove_repeated_points(geometry: OptGeoT, tolerance: FloatInt = 0.0, **kwargs: Unpack[UFuncKwargs]) -> OptGeoT: ...
@overload
def remove_repeated_points(
    geometry: ArrayLike1D[Geometry | None], tolerance: FloatInt = 0.0, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.object_]: ...
@overload
def remove_repeated_points(
    geometry: OptGeoArrayLikeSeq, tolerance: FloatInt = 0.0, **kwargs: Unpack[UFuncKwargs]
) -> GeoArray: ...

@overload
def reverse(geometry: OptGeoT, **kwargs: Unpack[UFuncKwargs]) -> OptGeoT: ...
@overload
def reverse(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def reverse(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...

@overload
def segmentize(geometry: OptGeoT, max_segment_length: FloatInt, **kwargs: Unpack[UFuncKwargs]) -> OptGeoT: ...
@overload
def segmentize(
    geometry: Geometry | None, max_segment_length: ArrayLike1D[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.object_]: ...
@overload
def segmentize(
    geometry: ArrayLike1D[Geometry | None], max_segment_length: ArrayLike1D[FloatInt] | FloatInt, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.object_]: ...
@overload
def segmentize(
    geometry: OptGeoArrayLike, max_segment_length: ArrayLikeSeq[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> GeoArray: ...
@overload
def segmentize(
    geometry: OptGeoArrayLikeSeq, max_segment_length: ArrayLike[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> GeoArray: ...

@overload
def simplify(
    geometry: OptGeoT, tolerance: FloatInt, preserve_topology: bool = True, **kwargs: Unpack[UFuncKwargs]
) -> OptGeoT: ...
@overload
def simplify(
    geometry: Geometry | None, tolerance: ArrayLike1D[FloatInt], preserve_topology: bool = True, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.object_]: ...
@overload
def simplify(
    geometry: ArrayLike1D[Geometry | None],
    tolerance: ArrayLike1D[FloatInt] | FloatInt,
    preserve_topology: bool = True,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def simplify(
    geometry: OptGeoArrayLike, tolerance: ArrayLikeSeq[FloatInt], preserve_topology: bool = True, **kwargs: Unpack[UFuncKwargs]
) -> GeoArray: ...
@overload
def simplify(
    geometry: OptGeoArrayLikeSeq, tolerance: ArrayLike[FloatInt], preserve_topology: bool = True, **kwargs: Unpack[UFuncKwargs]
) -> GeoArray: ...

@overload
def snap(geometry: OptGeoT, reference: Geometry, tolerance: FloatInt, **kwargs: Unpack[UFuncKwargs]) -> OptGeoT: ...
@overload
def snap(geometry: Geometry | None, reference: None, tolerance: FloatInt, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def snap(
    geometry: ArrayLike1D[Geometry | None],
    reference: ArrayLike1D[Geometry | None] | Geometry | None,
    tolerance: ArrayLike1D[FloatInt] | FloatInt,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def snap(
    geometry: Geometry | None,
    reference: ArrayLike1D[Geometry | None],
    tolerance: ArrayLike1D[FloatInt] | FloatInt,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def snap(
    geometry: Geometry | None, reference: Geometry | None, tolerance: ArrayLike1D[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.object_]: ...
@overload
def snap(
    geometry: OptGeoArrayLikeSeq, reference: OptGeoArrayLike, tolerance: ArrayLike[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> GeoArray: ...
@overload
def snap(
    geometry: OptGeoArrayLike, reference: OptGeoArrayLikeSeq, tolerance: ArrayLike[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> GeoArray: ...
@overload
def snap(
    geometry: OptGeoArrayLike, reference: OptGeoArrayLike, tolerance: ArrayLikeSeq[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> GeoArray: ...

@overload
def split(
    geometry: ArrayLike1D[Geometry | None],
    splitter: ArrayLike1D[Geometry | None] | Geometry | None,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def split(
    geometry: Geometry | None, splitter: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.object_]: ...
@overload
def split(geometry: OptGeoArrayLikeSeq, splitter: OptGeoArrayLike, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...
@overload
def split(geometry: OptGeoArrayLike, splitter: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...
@overload
def split(geometry: Geometry, splitter: Geometry, **kwargs: Unpack[UFuncKwargs]) -> GeometryCollection: ...

@overload
def voronoi_polygons(
    geometry: Geometry,
    tolerance: FloatInt = 0.0,
    extend_to: Geometry | None = None,
    only_edges: Literal[False] = False,
    ordered: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> GeometryCollection[Polygon]: ...
@overload
def voronoi_polygons(
    geometry: Geometry,
    tolerance: FloatInt,
    extend_to: Geometry | None,
    only_edges: Literal[True],
    ordered: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> LineString | MultiLineString: ...
@overload
def voronoi_polygons(
    geometry: Geometry,
    tolerance: FloatInt = 0.0,
    extend_to: Geometry | None = None,
    *,
    only_edges: Literal[True],
    ordered: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> LineString | MultiLineString: ...
@overload
def voronoi_polygons(
    geometry: Geometry,
    tolerance: FloatInt = 0.0,
    extend_to: Geometry | None = None,
    only_edges: bool = False,
    ordered: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> GeometryCollection[Polygon] | LineString | MultiLineString: ...
@overload
def voronoi_polygons(
    geometry: None,
    tolerance: FloatInt = 0.0,
    extend_to: Geometry | None = None,
    only_edges: bool = False,
    ordered: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> None: ...
@overload
def voronoi_polygons(
    geometry: Geometry | None,
    tolerance: FloatInt = 0.0,
    extend_to: Geometry | None = None,
    only_edges: bool = False,
    ordered: bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> GeometryCollection[Polygon] | LineString | MultiLineString | None: ...
@overload
def voronoi_polygons(
    geometry: ArrayLike1D[Geometry | None],
    tolerance: ArrayLike1D[FloatInt] | FloatInt = 0.0,
    extend_to: ArrayLike1D[Geometry | None] | Geometry | None = None,
    only_edges: ArrayLike1D[bool] | bool = False,
    ordered: ArrayLike1D[bool] | bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def voronoi_polygons(
    geometry: Geometry | None,
    tolerance: ArrayLike1D[FloatInt],
    extend_to: ArrayLike1D[Geometry | None] | Geometry | None = None,
    only_edges: ArrayLike1D[bool] | bool = False,
    ordered: ArrayLike1D[bool] | bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def voronoi_polygons(
    geometry: Geometry | None,
    tolerance: FloatInt,
    extend_to: ArrayLike1D[Geometry | None],
    only_edges: ArrayLike1D[bool] | bool = False,
    ordered: ArrayLike1D[bool] | bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def voronoi_polygons(
    geometry: Geometry | None,
    tolerance: FloatInt,
    extend_to: Geometry | None,
    only_edges: ArrayLike1D[bool],
    ordered: ArrayLike1D[bool] | bool = False,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def voronoi_polygons(
    geometry: Geometry | None,
    tolerance: FloatInt,
    extend_to: Geometry | None,
    only_edges: bool,
    ordered: ArrayLike1D[bool],
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload  # `geometry` as sequence-like
def voronoi_polygons(
    geometry: OptGeoArrayLikeSeq,
    tolerance: ArrayLike[FloatInt] = 0.0,
    extend_to: OptGeoArrayLike = None,
    only_edges: ArrayLike[bool] = False,
    ordered: ArrayLike[bool] = False,
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...
@overload  # `tolerance` as sequence-like
def voronoi_polygons(
    geometry: OptGeoArrayLike,
    tolerance: ArrayLikeSeq[FloatInt],
    extend_to: OptGeoArrayLike = None,
    only_edges: ArrayLike[bool] = False,
    ordered: ArrayLike[bool] = False,
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...
@overload
def voronoi_polygons(  # `extend_to` as positional sequence-like
    geometry: OptGeoArrayLike,
    tolerance: ArrayLike[FloatInt],
    extend_to: OptGeoArrayLikeSeq,
    only_edges: ArrayLike[bool] = False,
    ordered: ArrayLike[bool] = False,
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...
@overload  # `extend_to` as keyword sequence-like
def voronoi_polygons(
    geometry: OptGeoArrayLike,
    tolerance: ArrayLike[FloatInt] = 0.0,
    *,
    extend_to: OptGeoArrayLikeSeq,
    only_edges: ArrayLike[bool] = False,
    ordered: ArrayLike[bool] = False,
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...
@overload
def voronoi_polygons(  # `only_edges` as positional sequence-like
    geometry: OptGeoArrayLike,
    tolerance: ArrayLike[FloatInt],
    extend_to: OptGeoArrayLike,
    only_edges: ArrayLikeSeq[bool],
    ordered: ArrayLike[bool] = False,
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...
@overload
def voronoi_polygons(  # `only_edges` as keyword sequence-like
    geometry: OptGeoArrayLike,
    tolerance: ArrayLike[FloatInt] = 0.0,
    extend_to: OptGeoArrayLike = None,
    *,
    only_edges: ArrayLikeSeq[bool],
    ordered: ArrayLike[bool] = False,
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...
@overload  # `ordered` as positional sequence-like
def voronoi_polygons(
    geometry: OptGeoArrayLike,
    tolerance: ArrayLike[FloatInt],
    extend_to: OptGeoArrayLike,
    only_edges: ArrayLike[bool],
    ordered: ArrayLikeSeq[bool],
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...
@overload  # `ordered` as keyword sequence-like
def voronoi_polygons(
    geometry: OptGeoArrayLike,
    tolerance: ArrayLike[FloatInt] = 0.0,
    extend_to: OptGeoArrayLike = None,
    *,
    only_edges: ArrayLike[bool] = False,
    ordered: ArrayLikeSeq[bool],
    **kwargs: Unpack[UFuncKwargs],
) -> GeoArray: ...

@overload
def oriented_envelope(geometry: Point, **kwargs: Unpack[UFuncKwargs]) -> Point: ...
@overload
def oriented_envelope(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> BaseGeometry: ...
@overload
def oriented_envelope(geometry: None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def oriented_envelope(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> BaseGeometry | None: ...
@overload
def oriented_envelope(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def oriented_envelope(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...

minimum_rotated_rectangle = oriented_envelope

@overload
def minimum_bounding_circle(geometry: Point, **kwargs: Unpack[UFuncKwargs]) -> Point: ...
@overload
def minimum_bounding_circle(geometry: LineString | Polygon | BaseMultipartGeometry, **kwargs: Unpack[UFuncKwargs]) -> Polygon: ...
@overload
def minimum_bounding_circle(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> Polygon | Point: ...
@overload
def minimum_bounding_circle(geometry: None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def minimum_bounding_circle(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> Polygon | Point | None: ...
@overload
def minimum_bounding_circle(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def minimum_bounding_circle(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...

@overload
def minimum_width(geometry: Geometry, **kwargs: Unpack[UFuncKwargs]) -> LineString: ...
@overload
def minimum_width(geometry: None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def minimum_width(geometry: ArrayLike1D[Geometry | None], **kwargs: Unpack[UFuncKwargs]) -> Array1D[np.object_]: ...
@overload
def minimum_width(geometry: OptGeoArrayLikeSeq, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...
@overload
def minimum_width(geometry: Geometry | None, **kwargs: Unpack[UFuncKwargs]) -> LineString | None: ...

@overload
def maximum_inscribed_circle(
    geometry: Polygon | MultiPolygon, tolerance: FloatInt | None = None, **kwargs: Unpack[UFuncKwargs]
) -> LineString: ...
@overload
def maximum_inscribed_circle(geometry: None, tolerance: FloatInt | None = None, **kwargs: Unpack[UFuncKwargs]) -> None: ...
@overload
def maximum_inscribed_circle(
    geometry: Polygon | MultiPolygon | None, tolerance: FloatInt | None = None, **kwargs: Unpack[UFuncKwargs]
) -> LineString | None: ...
@overload
def maximum_inscribed_circle(
    geometry: ArrayLike1D[Geometry | None],
    tolerance: ArrayLike1D[FloatInt] | FloatInt | None = None,
    **kwargs: Unpack[UFuncKwargs],
) -> Array1D[np.object_]: ...
@overload
def maximum_inscribed_circle(
    geometry: Geometry | None, tolerance: ArrayLike1D[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.object_]: ...
@overload
def maximum_inscribed_circle(
    geometry: OptGeoArrayLikeSeq, tolerance: ArrayLike[FloatInt] | None = None, **kwargs: Unpack[UFuncKwargs]
) -> GeoArray: ...
@overload
def maximum_inscribed_circle(
    geometry: OptGeoArrayLike, tolerance: ArrayLikeSeq[FloatInt], **kwargs: Unpack[UFuncKwargs]
) -> GeoArray: ...

@overload
def orient_polygons(geometry: OptGeoT, *, exterior_cw: bool = False, **kwargs: Unpack[UFuncKwargs]) -> OptGeoT: ...
@overload
def orient_polygons(
    geometry: ArrayLike1D[Geometry | None], *, exterior_cw: bool = False, **kwargs: Unpack[UFuncKwargs]
) -> Array1D[np.object_]: ...
@overload
def orient_polygons(geometry: OptGeoArrayLikeSeq, *, exterior_cw: bool = False, **kwargs: Unpack[UFuncKwargs]) -> GeoArray: ...
