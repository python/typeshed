import sys
from _typeshed import SupportsWrite as SupportsWrite
from collections.abc import Sequence
from typing import Any, Literal, Protocol, TypeAlias, TypedDict, TypeVar, type_check_only

import numpy as np
import numpy.typing as npt

from .lib import Geometry

if sys.version_info >= (3, 12):
    from collections.abc import Buffer

_T = TypeVar("_T")
_T_co = TypeVar("_T_co", covariant=True)
_ScalarT = TypeVar("_ScalarT", bound=np.generic)
_DType = TypeVar("_DType", bound=np.dtype[Any])
_DType_co = TypeVar("_DType_co", covariant=True, bound=np.dtype[Any])
_ShapeT_co = TypeVar("_ShapeT_co", covariant=True, bound=tuple[int, ...])

GeoT = TypeVar("GeoT", bound=Geometry)  # noqa: Y001
OptGeoT = TypeVar("OptGeoT", bound=Geometry | None)  # noqa: Y001

@type_check_only
class SupportsArray(Protocol[_ShapeT_co, _DType_co]):
    def __array__(self) -> np.ndarray[_ShapeT_co, _DType_co]: ...

# TODO: revisit when mypy is happy with generic recursive type alias
# NestedSequence: TypeAlias = Sequence[_T] | Sequence[NestedSequence[_T]]
NestedSequence: TypeAlias = Sequence[_T] | Sequence[Sequence[_T]] | Sequence[Sequence[Sequence[_T]]]
DualArrayLike: TypeAlias = SupportsArray[Any, _DType] | NestedSequence[SupportsArray[Any, _DType]] | NestedSequence[_T]

# array-like sequences: objects accepted by np.array that produce at least 1-D arrays
if sys.version_info >= (3, 12):
    ArrayLikeSeq: TypeAlias = Buffer | DualArrayLike[np.dtype[Any], _T]
else:
    ArrayLikeSeq: TypeAlias = DualArrayLike[np.dtype[Any], _T]
GeoArrayLikeSeq: TypeAlias = ArrayLikeSeq[Geometry]
OptGeoArrayLikeSeq: TypeAlias = ArrayLikeSeq[Geometry | None]

# array-like: objects accepted by np.array that may also produce 0-D array
ArrayLike: TypeAlias = _T | ArrayLikeSeq[_T]
GeoArrayLike: TypeAlias = ArrayLike[Geometry]
OptGeoArrayLike: TypeAlias = ArrayLike[Geometry | None]

# There is no way to pronounce "array of BaseGeometry" currently because of the restriction on
# NDArray type variable to np.dtype and because np.object_ is not generic.
# Note the use of `BaseGeometry` instead of `Geometry` as the alias is used in return types.
GeoArray: TypeAlias = npt.NDArray[np.object_]

# Fixed-rank arrays. Can be imported from numpy.typing in 2.6
Array1D: TypeAlias = np.ndarray[tuple[int], np.dtype[_ScalarT]]
Array2D: TypeAlias = np.ndarray[tuple[int, int], np.dtype[_ScalarT]]
Array3D: TypeAlias = np.ndarray[tuple[int, int, int], np.dtype[_ScalarT]]

# 1-D array-like: a 1-D array (or a pandas series), or a sequence of scalars
ArrayLike1D: TypeAlias = np.ndarray[tuple[int], np.dtype[Any]] | SupportsArray[tuple[int], np.dtype[Any]] | Sequence[_T]
ArrayLike2D: TypeAlias = (
    np.ndarray[tuple[int, int], np.dtype[Any]] | SupportsArray[tuple[int, int], np.dtype[Any]] | Sequence[Sequence[_T]]
)
ArrayLike3D: TypeAlias = (
    np.ndarray[tuple[int, int, int], np.dtype[Any]]
    | SupportsArray[tuple[int, int, int], np.dtype[Any]]
    | Sequence[Sequence[Sequence[_T]]]
)
# Integer scalar: unlike `SupportsIndex`, it excludes arrays (they implement `__index__`).
IntLike: TypeAlias = int | np.integer[Any]

@type_check_only
class SupportsGeoInterface(Protocol):
    @property
    def __geo_interface__(self) -> dict[str, Any]: ...

# Unlike _typeshed.SupportsRead, this protocol does not require a length parameter
@type_check_only
class SupportsRead(Protocol[_T_co]):
    def read(self) -> _T_co: ...

CastingKind: TypeAlias = Literal["no", "equiv", "safe", "same_kind", "unsafe"]
OrderKind: TypeAlias = Literal["K", "A", "C", "F"]

@type_check_only
class _UFuncKwargsBase(TypedDict, total=False):
    where: npt.ArrayLike
    casting: CastingKind
    order: OrderKind
    dtype: np.dtype[Any] | type[Any]
    subok: bool

@type_check_only
class UFuncKwargs(_UFuncKwargsBase, total=False):
    out: npt.NDArray[Any] | tuple[npt.NDArray[Any], ...]

@type_check_only
class UFuncKwargsNoOut(_UFuncKwargsBase, total=False): ...
