# Qt base classes come from `pyqtgraph.Qt`, which typeshed cannot resolve; see README.md.
# pyright: reportUntypedBaseClass=false

import re
from _typeshed import Incomplete
from collections.abc import Callable, Iterable, Mapping, Sequence
from decimal import Decimal
from typing import Any, Literal, TypeAlias, TypedDict, TypeVar, overload
from typing_extensions import Self

import numpy as np
from numpy import clip as clip_array
from numpy.typing import ArrayLike, DTypeLike, NDArray

from .Qt import QtGui

__all__ = [
    "siScale",
    "siFormat",
    "siParse",
    "siEval",
    "siApply",
    "Color",
    "mkColor",
    "mkBrush",
    "mkPen",
    "hsvColor",
    "CIELabColor",
    "colorCIELab",
    "colorDistance",
    "colorTuple",
    "colorStr",
    "intColor",
    "glColor",
    "makeArrowPath",
    "eq",
    "affineSliceCoords",
    "affineSlice",
    "interweaveArrays",
    "interpolateArray",
    "subArray",
    "transformToArray",
    "transformCoordinates",
    "solve3DTransform",
    "solveBilinearTransform",
    "clip_scalar",
    "clip_array",
    "rescaleData",
    "applyLookupTable",
    "makeRGBA",
    "makeARGB",
    "makeQImage",
    "imageToArray",
    "colorToAlpha",
    "gaussianFilter",
    "downsample",
    "arrayToQPath",
    "isocurve",
    "traceImage",
    "isosurface",
    "invertQTransform",
    "pseudoScatter",
    "toposort",
    "disconnect",
    "SignalBlock",
]

_T = TypeVar("_T")

# Everything `mkColor` accepts. `QColor` and the Qt global colors are part of
# this union at runtime, but `pyqtgraph.Qt` is not stubbed here (see README.md),
# so they are covered by the trailing `Incomplete`.
_ColorArg: TypeAlias = (
    str  # a single-letter name from `Colors`, an SVG keyword, or "#RGB"/"#RGBA"/"#RRGGBB"/"#RRGGBBAA"
    | int  # index into the `intColor` palette
    | float  # greyscale, 0.0-1.0
    | tuple[float, float]  # (index, hues), as passed to `intColor`
    | tuple[int, int, int]
    | tuple[int, int, int, int]
    | Sequence[int]
    | Incomplete  # QColor, Qt.GlobalColor
)

# Anything `mkPen` accepts: a `QPen`, a color, a dict of pen options, or `None`
# for "no pen".
_PenArg: TypeAlias = _ColorArg | Mapping[str, Any] | None
# Anything `mkBrush` accepts: a `QBrush`, a color, or `None` for "no brush".
_BrushArg: TypeAlias = _ColorArg | None

Colors: dict[str, Incomplete]  # undocumented
SI_PREFIXES: str  # undocumented
SI_PREFIXES_ASCII: str  # undocumented
SI_PREFIX_EXPONENTS: dict[str, int]  # undocumented
FLOAT_REGEX_COMMA: re.Pattern[str]  # undocumented
FLOAT_REGEX_PERIOD: re.Pattern[str]  # undocumented
INT_REGEX: re.Pattern[str]  # undocumented

class HueKeywordArgs(TypedDict):
    hues: int
    values: int
    maxValue: int
    minValue: int
    maxHue: int
    minHue: int
    sat: int
    alpha: int

color_like: TypeAlias = (  # noqa: Y042
    str
    | float
    | tuple[int, int, int]
    | tuple[int, int, int, int]
    | tuple[float, float, float]
    | tuple[float, float, float, float]
    | tuple[int, HueKeywordArgs]
    | Incomplete  # QColor
)

def siScale(x: float | Decimal, minVal: float = 1e-25, allowUnicode: bool = True, power: float = 1) -> tuple[float, str]: ...
def siFormat(
    x: float,
    precision: int = 3,
    suffix: str = "",
    space: bool | str = True,
    error: float | None = None,
    minVal: float = 1e-25,
    allowUnicode: bool = True,
    power: float = 1,
) -> str: ...
def siParse(s: str, regex: re.Pattern[str] = ..., suffix: str | None = None) -> tuple[str, str, str]: ...

# Applying a negative exponent divides, so an `int` becomes a `float`.
# Other number types, such as `decimal.Decimal`, are preserved.
@overload
def siEval(
    s: str, typ: Callable[[str], float] = ..., regex: re.Pattern[str] = ..., suffix: str | None = None, unitPower: float = 1
) -> float: ...
@overload
def siEval(
    s: str, typ: Callable[[str], _T], regex: re.Pattern[str] = ..., suffix: str | None = None, unitPower: float = 1
) -> _T: ...

@overload
def siApply(val: float, siprefix: str, unitPower: float = 1) -> float: ...
@overload
def siApply(val: _T, siprefix: str, unitPower: float = 1) -> _T: ...

def float_regex_for_locale(locale=...) -> re.Pattern[str]: ...  # locale: QtCore.QLocale

class Color(QtGui.QColor):
    def __init__(self, *args: _ColorArg) -> None: ...
    def glColor(self) -> tuple[float, float, float, float]: ...
    def __getitem__(self, ind: int) -> int: ...

def mkColor(*args: _ColorArg): ...
def mkBrush(*args: _BrushArg, **kwds: _BrushArg): ...
def mkPen(*args: _PenArg, **kargs): ...
def hsvColor(hue: float, sat: float = 1.0, val: float = 1.0, alpha: float = 1.0): ...
def CIELabColor(L: float, a: float, b: float, alpha: float = 1.0): ...
def colorCIELab(qcol) -> NDArray[np.float64]: ...
def colorDistance(colors: Sequence[Incomplete], metric: str = "CIE76") -> NDArray[np.float64]: ...
def colorTuple(c) -> tuple[int, int, int, int]: ...
def colorStr(c) -> str: ...
def intColor(
    index: float,
    hues: float = 9,
    values: float = 1,
    maxValue: int = 255,
    minValue: int = 150,
    maxHue: int = 360,
    minHue: int = 0,
    sat: int = 255,
    alpha: int = 255,
): ...
def glColor(*args: _ColorArg, **kargs: _ColorArg) -> tuple[float, float, float, float]: ...
def makeArrowPath(
    headLen: float = 20,
    headWidth: float | None = None,
    tipAngle: float = 20,
    tailLen: float | None = 20,
    tailWidth: float = 3,
    baseAngle: float = 0,
): ...
def eq(a: object, b: object) -> bool: ...
def affineSliceCoords(
    shape: Sequence[int], origin: ArrayLike, vectors: ArrayLike, axes: Sequence[int]
) -> NDArray[np.float64]: ...

@overload
def affineSlice(
    data: NDArray[Any],
    shape: Sequence[int],
    origin: ArrayLike,
    vectors: ArrayLike,
    axes: Sequence[int],
    order: int = 1,
    *,
    returnCoords: Literal[True],
    **kargs,
) -> tuple[NDArray[Any], NDArray[np.float64]]: ...
@overload
def affineSlice(
    data: NDArray[Any],
    shape: Sequence[int],
    origin: ArrayLike,
    vectors: ArrayLike,
    axes: Sequence[int],
    order: int = 1,
    returnCoords: Literal[False] = False,
    **kargs,
) -> NDArray[Any]: ...
@overload
def affineSlice(
    data: NDArray[Any],
    shape: Sequence[int],
    origin: ArrayLike,
    vectors: ArrayLike,
    axes: Sequence[int],
    order: int = 1,
    returnCoords: bool = False,
    **kargs,
) -> Any: ...

def interweaveArrays(*args: NDArray[Any]) -> NDArray[Any]: ...
def interpolateArray(data: NDArray[Any], x: NDArray[Any], default: float = 0.0, order: int = 1) -> NDArray[Any]: ...
def subArray(data: ArrayLike, offset: int, shape: Sequence[int], stride: Sequence[int]) -> NDArray[Any]: ...
def transformToArray(tr) -> NDArray[np.float64]: ...
def transformCoordinates(tr, coords: NDArray[Any], transpose: bool = False) -> NDArray[Any]: ...

# Points are given as four `Vector`s or as an array of shape (4, 3).
def solve3DTransform(
    points1: Sequence[Incomplete] | NDArray[Any], points2: Sequence[Incomplete] | NDArray[Any]
) -> NDArray[np.float64]: ...

# Points are given as four `Point`s or QPointFs.
def solveBilinearTransform(points1: Sequence[Incomplete], points2: Sequence[Incomplete]) -> NDArray[np.float64]: ...
def clip_scalar(val: _T, vmin: _T, vmax: _T) -> _T: ...
def rescaleData(
    data: NDArray[Any],
    scale: float,
    offset: float,
    dtype: DTypeLike | None = None,
    clip: Sequence[float] | NDArray[Any] | None = None,
) -> NDArray[Any]: ...
def applyLookupTable(data: NDArray[Any], lut: ArrayLike) -> NDArray[Any]: ...
def makeRGBA(*args, **kwds) -> tuple[NDArray[np.ubyte], bool]: ...
def makeARGB(
    data: NDArray[Any],
    lut: ArrayLike | None = None,
    levels: ArrayLike | None = None,
    scale: float | None = None,
    useRGBA: bool = False,
    maskNans: bool = True,
    output: NDArray[Any] | None = None,
) -> tuple[NDArray[np.ubyte], bool]: ...
def ndarray_to_qimage(arr: NDArray[Any], fmt): ...  # undocumented
def makeQImage(imgData: NDArray[Any], alpha: bool | None = None, copy: bool = True, transpose: bool = True): ...
def ndarray_from_qimage(qimg) -> NDArray[Any]: ...  # undocumented
def imageToArray(img, copy: bool = False, transpose: bool = True) -> NDArray[Any]: ...
def colorToAlpha(data: NDArray[Any], color: NDArray[Any]) -> NDArray[np.ubyte]: ...
def gaussianFilter(data: NDArray[Any], sigma: float | Sequence[float]) -> NDArray[Any]: ...
def downsample(
    data: NDArray[Any],
    n: int | Sequence[int],
    axis: int | Sequence[int] = 0,
    xvals: str = "subsample",
    *,
    nanPolicy: Literal["propagate", "omit"] = "propagate",
) -> NDArray[Any]: ...
def arrayToQPath(
    x: NDArray[Any], y: NDArray[Any], connect: Literal["all", "pairs", "finite"] | NDArray[Any] = "all", finiteCheck: bool = True
): ...
def ndarray_from_qpolygonf(polyline) -> NDArray[np.float64]: ...  # undocumented
def create_qpolygonf(size: int): ...  # undocumented
def arrayToQPolygonF(x: NDArray[Any], y: NDArray[Any]): ...  # undocumented

@overload
def isocurve(data: NDArray[Any], level: float, connected: bool = False, extendToEdge: bool = False, *, path: Literal[True]): ...
@overload
def isocurve(
    data: NDArray[Any], level: float, connected: bool = False, extendToEdge: bool = False, path: Literal[False] = False
) -> list[Incomplete]: ...
@overload
def isocurve(data: NDArray[Any], level: float, connected: bool = False, extendToEdge: bool = False, path: bool = False): ...

def traceImage(image: NDArray[Any], values: NDArray[Any], smooth: float = 0.5) -> list[Incomplete]: ...  # list of QPainterPath
def isosurface(data: NDArray[Any], level: float) -> tuple[NDArray[np.float32], NDArray[np.uint32]]: ...
def invertQTransform(tr): ...
def pseudoScatter(
    data: NDArray[Any],
    spacing: float | None = None,
    shuffle: bool = True,
    bidir: bool = False,
    method: Literal["exact", "histogram"] = "exact",
) -> NDArray[np.float64]: ...
def toposort(
    deps: Mapping[_T, Iterable[_T]],
    nodes: Iterable[_T] | None = None,
    seen: set[_T] | None = None,
    stack: list[_T] | None = None,
    depth: int = 0,
) -> list[_T]: ...
def disconnect(signal, slot) -> bool: ...

class SignalBlock:
    signal: Incomplete
    slot: Incomplete
    def __init__(self, signal, slot) -> None: ...
    reconnect: bool
    def __enter__(self) -> Self: ...
    def __exit__(self, *args: object) -> None: ...
