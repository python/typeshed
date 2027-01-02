import enum
from _typeshed import Incomplete
from typing import Any

from numpy.typing import NDArray

from ..GLGraphicsItem import GLGraphicsItem

__all__ = ["GLLinePlotItem"]

SHADER_LEGACY: dict[Incomplete, str]
SHADER_CORE: dict[Incomplete, str]

class DirtyFlag(enum.Flag):
    POSITION = 1
    COLOR = 2

class GLLinePlotItem(GLGraphicsItem):
    pos: NDArray[Any] | None
    # 'lines' or 'line_strip'.
    mode: str
    width: float
    # An (N, 4) array of floats, or a single color.
    color: Incomplete
    # Takes the `setData()` keys plus 'glOptions'.
    def __init__(self, parentItem: GLGraphicsItem | None = None, **kwds) -> None: ...
    antialias: bool
    m_vbo_position: Incomplete
    m_vbo_color: Incomplete
    dirty_bits: DirtyFlag
    # Accepted keys: 'pos', 'color', 'width', 'mode', 'antialias'.
    def setData(self, **kwds) -> None: ...
    def upload_vbo(self, vbo, arr: NDArray[Any] | None) -> None: ...
    @staticmethod
    def getShaderProgram(): ...
    def paint(self) -> None: ...
