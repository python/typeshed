from _typeshed import FloatInt

import numpy as np

from ._geometry import GeometryType
from ._typing import Array1D, Array2D, ArrayLike, ArrayLikeSeq, OptGeoArrayLikeSeq

def to_ragged_array(
    geometries: OptGeoArrayLikeSeq, include_z: bool | None = None, include_m: bool | None = None
) -> tuple[GeometryType, Array2D[np.float64], tuple[Array1D[np.int32], ...]]: ...
def from_ragged_array(
    geometry_type: GeometryType, coords: ArrayLike[FloatInt], offsets: ArrayLikeSeq[int] | None = None
) -> Array1D[np.object_]: ...

__all__ = ["to_ragged_array", "from_ragged_array"]
