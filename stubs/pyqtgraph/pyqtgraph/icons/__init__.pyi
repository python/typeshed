from collections.abc import Sequence

__all__ = ["getGraphIcon", "getGraphPixmap"]

class GraphIcon:
    def __init__(self, path: str) -> None: ...
    @property
    def qicon(self): ...

def getGraphIcon(name: str): ...
def getGraphPixmap(name: str, size: Sequence[int] = (20, 20)): ...

auto: GraphIcon
ctrl: GraphIcon
default: GraphIcon
invisibleEye: GraphIcon
lock: GraphIcon
