from collections.abc import Sequence
from typing import Any, Literal

import numpy as np
from numpy.typing import ArrayLike, DTypeLike, NDArray

def downsample(
    data: NDArray[Any],
    n: int | Sequence[int],
    axis: int | Sequence[int] = 0,
    xvals: Literal["subsample", "downsample"] = "subsample",
) -> NDArray[Any]: ...

# `b` and `a` are the numerator/denominator coefficients of a linear filter.
def applyFilter(data: NDArray[Any], b: ArrayLike, a: ArrayLike, padding: int = 100, bidir: bool = True) -> NDArray[Any]: ...
def besselFilter(
    data: NDArray[Any], cutoff: float, order: int = 1, dt: float | None = None, btype: str = "low", bidir: bool = True
) -> NDArray[Any]: ...

# `order` is accepted but unused; the order is computed from the passband and stopband specs.
def butterworthFilter(
    data: NDArray[Any],
    wPass: float,
    wStop: float | None = None,
    gPass: float = 2.0,
    gStop: float = 20.0,
    order: int = 1,
    dt: float | None = None,
    btype: str = "low",
    bidir: bool = True,
) -> NDArray[Any]: ...
def rollingSum(data: NDArray[Any], n: int) -> NDArray[Any]: ...
def mode(data: NDArray[Any], bins: int | None = None) -> np.float64: ...
def modeFilter(data: NDArray[Any], window: int = 500, step: int | None = None, bins: int | None = None) -> NDArray[Any]: ...
def denoise(data: NDArray[Any], radius: int = 2, threshold: float = 4) -> NDArray[Any]: ...

# `x` holds the position of each sample. It is required, despite the default: `None` raises an `AttributeError`.
def adaptiveDetrend(data: NDArray[Any], x: NDArray[Any] | None = None, threshold: float = 3.0) -> NDArray[Any]: ...
def histogramDetrend(
    data: NDArray[Any], window: int = 500, bins: int = 50, threshold: float = 3.0, offsetOnly: bool = False
) -> NDArray[Any]: ...

# Each element is either a record array or a `(name, dtype, data)` tuple; a
# `None` dtype is guessed with `suggestDType`.
def concatenateColumns(data: Sequence[NDArray[Any] | tuple[str, DTypeLike | None, ArrayLike]]) -> NDArray[np.void]: ...
def suggestDType(x: object) -> np.dtype[Any] | type[object]: ...

# `dt` is the sample interval. It is required, despite the default: `None` raises an exception.
def removePeriodic(
    data: NDArray[Any], f0: float = 60.0, dt: float | None = None, harmonics: int = 10, samples: int = 4
) -> NDArray[Any]: ...
