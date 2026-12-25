from _typeshed import Incomplete
from typing import Any

import numpy as np
from numpy.typing import NDArray

from ..GLGraphicsItem import GLGraphicsItem, _GLOptionsArg

__all__ = ["GLImageItem"]

SHADER_LEGACY: dict[Incomplete, str]
SHADER_CORE: dict[Incomplete, str]

class GLImageItem(GLGraphicsItem):
    smooth: bool
    texture: Incomplete
    m_vbo_position: Incomplete
    # `data` must be a 3D (x, y, RGBA) array of dtype ubyte.
    def __init__(
        self,
        data: NDArray[np.uint8],
        smooth: bool = False,
        glOptions: _GLOptionsArg = "translucent",
        parentItem: GLGraphicsItem | None = None,
    ) -> None: ...
    data: NDArray[Any]
    def setData(self, data: NDArray[np.uint8]) -> None: ...
    @staticmethod
    def getShaderProgram(): ...
    def paint(self) -> None: ...
