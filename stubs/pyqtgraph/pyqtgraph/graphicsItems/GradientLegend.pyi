from _typeshed import Incomplete

from ..colormap import ColorMap
from .UIGraphicsItem import UIGraphicsItem

__all__ = ["GradientLegend"]

class GradientLegend(UIGraphicsItem):
    size: tuple[float, float]
    offset: tuple[float, float]
    brush: Incomplete
    pen: Incomplete
    textPen: Incomplete
    labels: dict[str, float]  # maps label text to a position in the range 0.0-1.0
    gradient: Incomplete
    def __init__(self, size: tuple[float, float], offset: tuple[float, float]) -> None: ...
    def setGradient(self, g) -> None: ...
    def setColorMap(self, colormap: ColorMap) -> None: ...
    # The remaining arguments are passed on to `intColor`.
    def setIntColorScale(self, minVal: int, maxVal: int, *args: int, **kargs: int) -> None: ...
    def setLabels(self, l: dict[str, float]) -> None: ...
    b: list[float]
    def paint(self, p, opt, widget) -> None: ...
