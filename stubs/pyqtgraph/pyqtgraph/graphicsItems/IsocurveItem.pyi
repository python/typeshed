from _typeshed import Incomplete
from typing import Any, Literal

from numpy.typing import NDArray

from ..functions import _BrushArg, _PenArg
from .GraphicsObject import GraphicsObject

__all__ = ["IsocurveItem"]

class IsocurveItem(GraphicsObject):
    level: float
    # Shadows `QGraphicsItem.data`; `NDArray[Any] | None` on an instance.
    data: Incomplete
    path: Incomplete
    axisOrder: Literal["row-major", "col-major"]
    def __init__(
        self,
        data: NDArray[Any] | None = None,
        level: float = 0,
        pen: _PenArg = "w",
        axisOrder: Literal["row-major", "col-major"] | None = None,
    ) -> None: ...
    def setData(self, data: NDArray[Any] | None, level: float | None = None) -> None: ...
    def setLevel(self, level: float) -> None: ...
    pen: Incomplete
    def setPen(self, *args: _PenArg, **kwargs) -> None: ...
    brush: Incomplete
    def setBrush(self, *args: _BrushArg, **kwargs) -> None: ...
    def updateLines(self, data: NDArray[Any] | None, level: float | None) -> None: ...
    def boundingRect(self): ...
    def generatePath(self) -> None: ...
    def paint(self, p, *args) -> None: ...
