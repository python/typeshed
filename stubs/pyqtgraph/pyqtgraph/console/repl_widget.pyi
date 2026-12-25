# Qt base classes come from `pyqtgraph.Qt`, which typeshed cannot resolve; see README.md.
# pyright: reportUntypedBaseClass=false

import types
from _typeshed import Incomplete
from collections.abc import Callable
from typing import Any, Literal, TypeAlias

from ..Qt import QtCore, QtWidgets
from .CmdInput import CmdInput

_TextStyle: TypeAlias = Literal["command", "output", "output_first_line"]

class ReplWidget(QtWidgets.QWidget):
    sigCommandEntered: Incomplete
    sigCommandRaisedException: Incomplete
    textStyles: dict[_TextStyle, tuple[Incomplete, Incomplete]]  # maps to (QTextCharFormat, QTextBlockFormat)
    layout: Incomplete  # QtWidgets.QVBoxLayout
    output: Incomplete  # QtWidgets.QTextEdit
    inputWidget: Incomplete  # QtWidgets.QWidget
    inputLayout: Incomplete  # QtWidgets.QHBoxLayout
    input: CmdInput
    guiCheckbox: Incomplete  # QtWidgets.QCheckBox, only set if `allowNonGuiExecution` is true
    # `globals` and `locals` are called for every command to look up the current namespaces.
    def __init__(
        self,
        globals: Callable[[], dict[str, Any]],
        locals: Callable[[], dict[str, Any]],
        parent=None,
        allowNonGuiExecution: bool = False,
    ) -> None: ...
    def handleCommand(self, cmd: str) -> None: ...
    def handleCommandExecuted(self) -> None: ...
    def handleException(self, exc: Exception) -> None: ...
    def write(self, strn: str, style: _TextStyle = "output", scrollToBottom: bool | Literal["auto"] = "auto") -> None: ...

class ReplThread(QtCore.QThread):
    sigCommandEntered: Incomplete
    sigCommandRaisedException: Incomplete
    sigCommandExecuted: Incomplete
    sigInputGenerated: Incomplete
    sigMultilineChanged: Incomplete
    ps1: str
    ps2: str
    def __init__(
        self, repl: ReplWidget, globals_: Callable[[], dict[str, Any]], locals_: Callable[[], dict[str, Any]], parent=None
    ) -> None: ...
    def queueCommand(self, cmd: str) -> None: ...
    def run(self) -> None: ...
    def runCmd(self, cmd: str) -> None: ...
    # `scrollToBottom` is emitted through a signal declared as `(str, str, str)`.
    def write(self, strn: str, style: _TextStyle = "output", scrollToBottom: str = "auto") -> None: ...
    def displayException(self) -> None: ...

class StdoutInterceptor:
    writeFn: Incomplete
    def __init__(self, writeFn) -> None: ...
    def realOutputFiles(self) -> tuple[Incomplete, Incomplete]: ...
    def print(self, *args: object) -> None: ...
    def flush(self) -> None: ...
    def fileno(self) -> Literal[1]: ...
    def write(self, strn: str) -> None: ...
    def __enter__(self) -> None: ...
    def __exit__(
        self, exc_type: type[BaseException] | None, exc_val: BaseException | None, exc_tb: types.TracebackType | None
    ) -> None: ...
