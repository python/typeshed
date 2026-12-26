from _typeshed import Incomplete
from collections.abc import Collection, Sequence
from typing import Any

from numpy.typing import NDArray

from ..functions import _PenArg
from .UIGraphicsItem import UIGraphicsItem

__all__ = ["VTickGroup"]

class VTickGroup(UIGraphicsItem):
    path: Incomplete
    ticks: list[Incomplete]
    xvals: Collection[float]
    # `[low, high]` as a fraction of the view height; 0 is the bottom, 1 the top.
    yrange: Sequence[float] | NDArray[Any]
    def __init__(
        self, xvals: Collection[float] | None = None, yrange: Sequence[float] | NDArray[Any] | None = None, pen: _PenArg = None
    ) -> None: ...
    pen: Incomplete
    def setPen(self, *args: _PenArg, **kwargs) -> None: ...
    def setXVals(self, vals: Collection[float]) -> None: ...
    def setYRange(self, vals: Collection[float]) -> None: ...
    # VTickGroup never affects view autoscaling, so this is always None.
    def dataBounds(self, *args, **kargs) -> None: ...
    def yRange(self) -> Sequence[float]: ...
    def rebuildTicks(self) -> None: ...
    def paint(self, p, *args) -> None: ...
