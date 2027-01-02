from _typeshed import FloatInt
from collections.abc import Callable, Sequence
from typing import Literal, overload

import numpy as np
from numpy.typing import ArrayLike, NDArray

from ._typing import Array1D, Array2D, ArrayLike1D, ArrayLikeSeq, GeoArray, GeoT, OptGeoArrayLike, OptGeoArrayLikeSeq, OptGeoT
from .lib import Geometry

__all__ = ["transform", "count_coordinates", "get_coordinates", "set_coordinates", "transform_coordseq"]

@overload
def transform(
    geometry: OptGeoT,
    transformation: Callable[[Array2D[np.float64]], NDArray[np.float64]],
    include_z: bool = False,
    *,
    interleaved: bool = True,
) -> OptGeoT: ...
@overload
def transform(
    geometry: ArrayLike1D[Geometry | None],
    transformation: Callable[[Array2D[np.float64]], NDArray[np.float64]],
    include_z: bool = False,
    *,
    interleaved: bool = True,
) -> Array1D[np.object_]: ...
@overload
def transform(
    geometry: OptGeoArrayLikeSeq,
    transformation: Callable[[Array2D[np.float64]], NDArray[np.float64]],
    include_z: bool = False,
    *,
    interleaved: bool = True,
) -> GeoArray: ...

@overload
def transform_coordseq(
    geometry: OptGeoT,
    transformation: Callable[[Array2D[np.float64]], NDArray[np.float64]],
    *,
    include_z: bool | None = False,
    interleaved: bool = True,
) -> OptGeoT: ...
@overload
def transform_coordseq(
    geometry: ArrayLike1D[Geometry | None],
    transformation: Callable[[Array2D[np.float64]], NDArray[np.float64]],
    *,
    include_z: bool | None = False,
    interleaved: bool = True,
) -> Array1D[np.object_]: ...
@overload
def transform_coordseq(
    geometry: ArrayLike1D[Geometry | None],
    transformation: Callable[..., Sequence[ArrayLike] | NDArray[np.float64]],
    *,
    include_z: bool | None = False,
    interleaved: Literal[False],
) -> Array1D[np.object_]: ...
@overload
def transform_coordseq(
    geometry: OptGeoArrayLikeSeq,
    transformation: Callable[[Array2D[np.float64]], NDArray[np.float64]],
    *,
    include_z: bool | None = False,
    interleaved: bool = True,
) -> GeoArray: ...
@overload
def transform_coordseq(
    geometry: OptGeoT,
    transformation: Callable[..., Sequence[ArrayLike] | NDArray[np.float64]],
    *,
    include_z: bool | None = False,
    interleaved: Literal[False],
) -> OptGeoT: ...
@overload
def transform_coordseq(
    geometry: OptGeoArrayLikeSeq,
    transformation: Callable[..., Sequence[ArrayLike] | NDArray[np.float64]],
    *,
    include_z: bool | None = False,
    interleaved: Literal[False],
) -> GeoArray: ...

def count_coordinates(geometry: OptGeoArrayLike) -> int: ...

@overload
def get_coordinates(
    geometry: OptGeoArrayLike, include_z: bool = False, return_index: Literal[False] = False, *, include_m: bool = False
) -> Array2D[np.float64]: ...
@overload
def get_coordinates(
    geometry: OptGeoArrayLike, include_z: bool = False, *, return_index: Literal[True], include_m: bool = False
) -> tuple[Array2D[np.float64], Array1D[np.int64]]: ...
@overload
def get_coordinates(
    geometry: OptGeoArrayLike, include_z: bool, return_index: Literal[True], *, include_m: bool = False
) -> tuple[Array2D[np.float64], Array1D[np.int64]]: ...
@overload
def get_coordinates(
    geometry: OptGeoArrayLike, include_z: bool = False, *, return_index: bool, include_m: bool = False
) -> Array2D[np.float64] | tuple[Array2D[np.float64], Array1D[np.int64]]: ...
@overload
def get_coordinates(
    geometry: OptGeoArrayLike, include_z: bool, return_index: bool, *, include_m: bool = False
) -> Array2D[np.float64] | tuple[Array2D[np.float64], Array1D[np.int64]]: ...

@overload
def set_coordinates(geometry: GeoT, coordinates: ArrayLikeSeq[FloatInt]) -> GeoT: ...
@overload
def set_coordinates(geometry: ArrayLike1D[Geometry | None], coordinates: ArrayLikeSeq[FloatInt]) -> Array1D[np.object_]: ...
@overload
def set_coordinates(geometry: OptGeoArrayLikeSeq, coordinates: ArrayLikeSeq[FloatInt]) -> GeoArray: ...
