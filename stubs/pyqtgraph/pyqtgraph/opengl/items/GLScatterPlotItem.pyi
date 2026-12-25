import enum
from _typeshed import Incomplete
from typing import Any

from numpy.typing import NDArray

from ..GLGraphicsItem import GLGraphicsItem

__all__ = ["GLScatterPlotItem"]

SHADER_LEGACY: dict[Incomplete, str]
SHADER_CORE: dict[Incomplete, str]

class DirtyFlag(enum.Flag):
    POSITION = 1
    COLOR = 2
    SIZE = 4

class GLScatterPlotItem(GLGraphicsItem):
    pos: NDArray[Any] | None
    # A single size for every spot, or an (N,) array of sizes.
    size: float | NDArray[Any]
    # An (N, 4) array of floats, or a single color.
    color: Incomplete
    pxMode: bool
    m_vbo_position: Incomplete
    m_vbo_color: Incomplete
    m_vbo_size: Incomplete
    dirty_bits: DirtyFlag
    # Takes the `setData()` keys plus 'glOptions'.
    def __init__(self, parentItem: GLGraphicsItem | None = None, **kwds) -> None: ...
    # Accepted keys: 'pos', 'color', 'size', 'pxMode'.
    def setData(self, **kwds) -> None: ...
    def upload_vbo(self, vbo, arr: NDArray[Any] | None) -> None: ...
    @staticmethod
    def getShaderProgram(): ...
    def paint(self) -> None: ...
