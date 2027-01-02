# Qt base classes come from `pyqtgraph.Qt`, which typeshed cannot resolve; see README.md.
# pyright: reportUntypedBaseClass=false

import enum
from _typeshed import Incomplete, MaybeNone
from collections.abc import Sequence
from typing import Any

import numpy as np
from numpy.typing import NDArray

from ..colormap import ColorMap
from ..Qt import QtCore
from .GraphicsObject import GraphicsObject

__all__ = ["PColorMeshItem"]

class DirtyFlag(enum.Flag):
    XY = 1
    Z = 2
    LUT = 4
    DIM = 8

class QuadInstances:
    nrows: int
    ncols: int
    pointsarray: Incomplete
    def __init__(self) -> None: ...
    polys: NDArray[np.object_]
    def resize(self, nrows: int, ncols: int) -> None: ...
    def ndarray(self) -> NDArray[Any]: ...
    def instances(self) -> NDArray[np.object_]: ...

class PColorMeshItem(GraphicsObject):
    sigLevelsChanged: Incomplete
    qpicture: Incomplete
    # `x` and `y` shadow `QGraphicsItem.x`/`QGraphicsItem.y`; both are
    # `NDArray[Any] | None` on an instance, as is `z`.
    x: Incomplete
    y: Incomplete
    z: NDArray[Any] | None
    glstate: OpenGLState | None
    edgecolors: Incomplete
    antialiasing: bool
    levels: tuple[float, float] | None
    cmap: ColorMap | None
    lut_qcolor: Sequence[Incomplete]
    quads: QuadInstances
    # Call signature is `PColorMeshItem([x, y,] z, **kwargs)`; `kwargs` accepts
    # `colorMap`, `levels`, `enableAutoLevels`, `edgecolors` and `antialiasing`.
    def __init__(self, *args, **kwargs) -> None: ...
    # `setData([x, y,] z, autoLevels=...)`.
    def setData(self, *args, **kwargs) -> None: ...
    def setLevels(self, levels: Sequence[float] | NDArray[Any], update: bool = True) -> None: ...
    def getLevels(self) -> tuple[float, float] | MaybeNone: ...
    def setLookupTable(self, lut: Sequence[Incomplete], update: bool = True) -> None: ...
    def getColorMap(self) -> ColorMap | None: ...
    def setColorMap(self, cmap: ColorMap) -> None: ...
    def enableAutoLevels(self) -> None: ...
    def disableAutoLevels(self) -> None: ...
    def paint(self, painter, opt, widget) -> None: ...
    def paintGL(self, widget) -> None: ...
    def width(self) -> float: ...
    def height(self) -> float: ...
    def dataBounds(
        self, ax: int, frac: float = 1.0, orthoRange: Sequence[float] | None = None
    ) -> tuple[float, float] | tuple[None, None]: ...
    def pixelPadding(self) -> float: ...
    def boundingRect(self): ...

class OpenGLState(QtCore.QObject):
    VERT_SRC_COMPAT: str
    FRAG_SRC_COMPAT: str
    VERT_SRC: str
    FRAG_SRC: str
    context: Incomplete
    render_cache: Incomplete
    m_vao: Incomplete
    m_vbo_pos: Incomplete
    m_vbo_lum: Incomplete
    m_vbo_ind: Incomplete
    m_texture: Incomplete
    flat_shading: bool
    def __init__(self, parent) -> None: ...
    def setup(self, context) -> None: ...
    def cleanup(self) -> None: ...
    def setTextureLut(self, lut) -> None: ...
    def dataChange(self, dirtyFlags: DirtyFlag) -> None: ...
