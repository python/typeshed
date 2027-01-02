# Qt base classes come from `pyqtgraph.Qt`, which typeshed cannot resolve; see README.md.
# pyright: reportUntypedBaseClass=false

from _typeshed import Incomplete
from typing import Any

import numpy as np
from numpy.typing import NDArray

from ..Qt import QtWidgets

__all__ = ["RawImageWidget", "RawImageGLWidget"]

class RawImageWidget(QtWidgets.QWidget):
    scaled: bool
    # the `(img, args, kargs)` passed to the last `setImage` call
    opts: tuple[Any, ...] | None
    image: Incomplete  # QImage
    def __init__(self, parent=None, scaled: bool = False) -> None: ...
    # `img` has shape (x, y), (x, y, 3) or (x, y, 4); the extra arguments go to `functions.makeARGB`
    def setImage(self, img: NDArray[Any], *args, **kargs) -> None: ...
    def paintEvent(self, ev) -> None: ...

def checkCudaErrors(result): ...  # undocumented

class RawImageGLWidget(QtWidgets.QOpenGLWidget):
    image: NDArray[np.ubyte] | None
    uploaded: bool
    smooth: bool
    opts: tuple[Any, ...] | None
    gfx_resource: Incomplete
    m_texture: Incomplete
    m_blitter: Incomplete
    try_cuda: bool
    glfn: Incomplete
    def __init__(self, parent=None, smooth: bool = False) -> None: ...
    def setImage(self, img: NDArray[Any], *args, **kargs) -> None: ...
    def initializeGL(self) -> None: ...
    def cleanup(self) -> None: ...
    def uploadTexture(self) -> None: ...
    def paintGL(self) -> None: ...
