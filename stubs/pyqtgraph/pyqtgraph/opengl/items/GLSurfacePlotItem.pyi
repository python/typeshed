from typing import Any, ClassVar

from numpy.typing import NDArray

from ..GLGraphicsItem import GLGraphicsItem
from .GLLinePlotItem import GLLinePlotItem
from .GLMeshItem import GLMeshItem

__all__ = ["GLSurfacePlotItem"]

class GLSurfacePlotItem(GLMeshItem):
    mesh_keys: ClassVar[tuple[str, ...]]
    grid_keys: ClassVar[tuple[str, ...]]
    lineplot: GLLinePlotItem
    # Takes the `setData()` arguments; all other keyword arguments go to
    # `GLMeshItem.__init__()`.
    def __init__(
        self,
        parentItem: GLGraphicsItem | None = None,
        *,
        x: NDArray[Any] | None = None,
        y: NDArray[Any] | None = None,
        z: NDArray[Any] | None = None,
        colors: NDArray[Any] | None = None,
        showGrid: bool = False,
        lineColor=(0, 0, 0, 1),
        lineWidth: float = 1.0,
        lineAntialias: bool = False,
        **kwds,
    ) -> None: ...
    # `x` and `y` are 1D grid positions, `z` is a 2D (len(x), len(y)) array of
    # heights and `colors` is a (width, height, 4) array. The `line*` arguments
    # style the wireframe that `showGrid` enables. Data that is not passed is left
    # unchanged.
    def setData(
        self,
        *,
        x: NDArray[Any] | None = None,
        y: NDArray[Any] | None = None,
        z: NDArray[Any] | None = None,
        colors: NDArray[Any] | None = None,
        showGrid: bool = ...,
        lineColor=...,
        lineWidth: float = ...,
        lineAntialias: bool = ...,
    ) -> None: ...
    def generateFaces(self) -> None: ...
    def paint(self) -> None: ...
