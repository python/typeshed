from _typeshed import MaybeNone

from ...functions import _ColorArg
from ..GLGraphicsItem import GLGraphicsItem, _GLOptionsArg
from .GLLinePlotItem import GLLinePlotItem

__all__ = ["GLGridItem"]

class GLGridItem(GLGraphicsItem):
    lineplot: GLLinePlotItem
    def __init__(
        self,
        size=None,
        color: _ColorArg = (255, 255, 255, 76.5),
        antialias: bool = True,
        glOptions: _GLOptionsArg = "translucent",
        parentItem: GLGraphicsItem | None = None,
    ) -> None: ...
    # Either x/y/z, or a single QVector3D as `size`.
    def setSize(self, x: float | None = None, y: float | None = None, z: float | None = None, size=None) -> None: ...
    def size(self) -> list[float | MaybeNone]: ...
    # Either x/y/z, or a single QVector3D as `spacing`.
    def setSpacing(self, x: float | None = None, y: float | None = None, z: float | None = None, spacing=None) -> None: ...
    def spacing(self) -> list[float | MaybeNone]: ...
    def setColor(self, color: _ColorArg) -> None: ...
    def color(self): ...
    def updateLines(self) -> None: ...
