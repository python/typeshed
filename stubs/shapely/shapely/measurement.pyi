from _typeshed import FloatInt
from typing import overload

import numpy as np
from numpy.typing import NDArray

from ._typing import Array1D, Array2D, ArrayLike, ArrayLike1D, ArrayLikeSeq, OptGeoArrayLike, OptGeoArrayLikeSeq
from .lib import Geometry

__all__ = [
    "area",
    "bounds",
    "distance",
    "frechet_distance",
    "hausdorff_distance",
    "length",
    "minimum_bounding_radius",
    "minimum_clearance",
    "total_bounds",
]

@overload
def area(geometry: Geometry | None, **kwargs) -> np.float64: ...
@overload
def area(geometry: ArrayLike1D[Geometry | None], **kwargs) -> Array1D[np.float64]: ...
@overload
def area(geometry: OptGeoArrayLikeSeq, **kwargs) -> NDArray[np.float64]: ...

@overload
def distance(a: Geometry | None, b: Geometry | None, **kwargs) -> np.float64: ...
@overload
def distance(
    a: ArrayLike1D[Geometry | None], b: ArrayLike1D[Geometry | None] | Geometry | None, **kwargs
) -> Array1D[np.float64]: ...
@overload
def distance(a: Geometry | None, b: ArrayLike1D[Geometry | None], **kwargs) -> Array1D[np.float64]: ...
@overload
def distance(a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, **kwargs) -> NDArray[np.float64]: ...
@overload
def distance(a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, **kwargs) -> NDArray[np.float64]: ...

# bounds appends an axis of length 4: (xmin, ymin, xmax, ymax)
@overload
def bounds(geometry: Geometry | None, **kwargs) -> Array1D[np.float64]: ...
@overload
def bounds(geometry: ArrayLike1D[Geometry | None], **kwargs) -> Array2D[np.float64]: ...
@overload
def bounds(geometry: OptGeoArrayLikeSeq, **kwargs) -> NDArray[np.float64]: ...

def total_bounds(geometry: OptGeoArrayLike, **kwargs) -> Array1D[np.float64]: ...

@overload
def length(geometry: Geometry | None, **kwargs) -> np.float64: ...
@overload
def length(geometry: ArrayLike1D[Geometry | None], **kwargs) -> Array1D[np.float64]: ...
@overload
def length(geometry: OptGeoArrayLikeSeq, **kwargs) -> NDArray[np.float64]: ...

@overload
def hausdorff_distance(a: Geometry | None, b: Geometry | None, densify: FloatInt | None = None, **kwargs) -> np.float64: ...
@overload
def hausdorff_distance(
    a: Geometry | None, b: Geometry | None, densify: ArrayLike1D[FloatInt], **kwargs
) -> Array1D[np.float64]: ...
@overload
def hausdorff_distance(
    a: ArrayLike1D[Geometry | None],
    b: ArrayLike1D[Geometry | None] | Geometry | None,
    densify: ArrayLike1D[FloatInt] | FloatInt | None = None,
    **kwargs,
) -> Array1D[np.float64]: ...
@overload
def hausdorff_distance(
    a: Geometry | None, b: ArrayLike1D[Geometry | None], densify: ArrayLike1D[FloatInt] | FloatInt | None = None, **kwargs
) -> Array1D[np.float64]: ...
@overload
def hausdorff_distance(
    a: OptGeoArrayLike, b: OptGeoArrayLike, densify: ArrayLikeSeq[FloatInt], **kwargs
) -> NDArray[np.float64]: ...
@overload
def hausdorff_distance(
    a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, densify: ArrayLike[FloatInt] | None = None, **kwargs
) -> NDArray[np.float64]: ...
@overload
def hausdorff_distance(
    a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, densify: ArrayLike[FloatInt] | None = None, **kwargs
) -> NDArray[np.float64]: ...

@overload
def frechet_distance(a: Geometry | None, b: Geometry | None, densify: FloatInt | None = None, **kwargs) -> np.float64: ...
@overload
def frechet_distance(a: Geometry | None, b: Geometry | None, densify: ArrayLike1D[FloatInt], **kwargs) -> Array1D[np.float64]: ...
@overload
def frechet_distance(
    a: ArrayLike1D[Geometry | None],
    b: ArrayLike1D[Geometry | None] | Geometry | None,
    densify: ArrayLike1D[FloatInt] | FloatInt | None = None,
    **kwargs,
) -> Array1D[np.float64]: ...
@overload
def frechet_distance(
    a: Geometry | None, b: ArrayLike1D[Geometry | None], densify: ArrayLike1D[FloatInt] | FloatInt | None = None, **kwargs
) -> Array1D[np.float64]: ...
@overload
def frechet_distance(
    a: OptGeoArrayLike, b: OptGeoArrayLike, densify: ArrayLikeSeq[FloatInt], **kwargs
) -> NDArray[np.float64]: ...
@overload
def frechet_distance(
    a: OptGeoArrayLikeSeq, b: OptGeoArrayLike, densify: ArrayLike[FloatInt] | None = None, **kwargs
) -> NDArray[np.float64]: ...
@overload
def frechet_distance(
    a: OptGeoArrayLike, b: OptGeoArrayLikeSeq, densify: ArrayLike[FloatInt] | None = None, **kwargs
) -> NDArray[np.float64]: ...

@overload
def minimum_clearance(geometry: Geometry | None, **kwargs) -> np.float64: ...
@overload
def minimum_clearance(geometry: ArrayLike1D[Geometry | None], **kwargs) -> Array1D[np.float64]: ...
@overload
def minimum_clearance(geometry: OptGeoArrayLikeSeq, **kwargs) -> NDArray[np.float64]: ...

@overload
def minimum_bounding_radius(geometry: Geometry | None, **kwargs) -> np.float64: ...
@overload
def minimum_bounding_radius(geometry: ArrayLike1D[Geometry | None], **kwargs) -> Array1D[np.float64]: ...
@overload
def minimum_bounding_radius(geometry: OptGeoArrayLikeSeq, **kwargs) -> NDArray[np.float64]: ...
