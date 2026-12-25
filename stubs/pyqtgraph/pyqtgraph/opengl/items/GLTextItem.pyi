from _typeshed import Incomplete
from collections.abc import Sequence
from typing import Any

from numpy.typing import NDArray

from ..GLGraphicsItem import GLGraphicsItem

__all__ = ["GLTextItem"]

class GLTextItem(GLGraphicsItem):
    pos: NDArray[Any] | Sequence[float]
    color: Incomplete
    text: str
    font: Incomplete
    alignment: Incomplete
    # Takes the `setData()` keys plus 'glOptions'.
    def __init__(self, parentItem: GLGraphicsItem | None = None, **kwds) -> None: ...
    # Accepted keys: 'pos', 'color', 'text', 'font', 'alignment'.
    def setData(self, **kwds) -> None: ...
    def paint(self) -> None: ...
    def compute_projection(self): ...
    # Shifts the given `QPointF` in place and returns it.
    def align_text(self, pos): ...
