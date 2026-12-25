# Qt base classes come from `pyqtgraph.Qt`, which typeshed cannot resolve; see README.md.
# pyright: reportUntypedBaseClass=false

from _typeshed import Incomplete

from ..Qt import QtWidgets

class CmdInput(QtWidgets.QLineEdit):
    sigExecuteCmd: Incomplete
    ps1: str
    ps2: str
    history: list[str]
    ptr: int
    def __init__(self, parent) -> None: ...
    def setMultiline(self, ml: bool) -> None: ...
    def keyPressEvent(self, ev) -> None: ...
    def execCmd(self) -> None: ...
    def setHistory(self, num: int) -> None: ...
