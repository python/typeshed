from _typeshed import Incomplete
from collections.abc import Callable, Sequence

from numpy.typing import ArrayLike

from .GraphicsObject import GraphicsObject

__all__ = ["BoxplotItem"]

DEFAULT_BOX_WIDTH: float  # undocumented
DEFAULT_SYM_SIZE: int  # undocumented

def IQR_1p5(data: ArrayLike) -> tuple[float, float]: ...  # undocumented
def validateWhiskerFunc(func: object) -> bool: ...  # undocumented

class BoxplotItem(GraphicsObject):
    opts: dict[str, Incomplete]
    whiskerFunc: Callable[[Incomplete], tuple[float, float]]
    picture: Incomplete  # QtGui.QPicture | None
    outlierData: dict[float, Incomplete]  # maps each box location to an array of outliers
    # Accepts any keyword accepted by `setData`.
    def __init__(self, **opts) -> None: ...
    # Accepts loc, data, locAsX, width, pen, brush, medianPen, outlier, symbol, symbolSize,
    # symbolPen, and symbolBrush. `data` must be a list of array-likes or a 2D array.
    def setData(self, **opts) -> None: ...
    # `func` maps a 1D array-like to `(lower whisker, upper whisker)`.
    def setWhiskerFunc(self, func: Callable[[Incomplete], tuple[float, float]]) -> None: ...
    def generatePicture(self) -> None: ...
    def paint(self, p, *args) -> None: ...
    def boundingRect(self): ...
    def calculateDataBounds(self): ...
    def dataBounds(self, ax: int, frac: float = 1.0, orthoRange: Sequence[float] | None = None) -> list[float]: ...
    def pixelPadding(self) -> float: ...
