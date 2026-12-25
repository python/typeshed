import subprocess
import threading
from _typeshed import Incomplete, StrPath
from collections.abc import Callable, Mapping
from typing import Any, Literal

from .remoteproxy import ClosedError as ClosedError, NoResultError as NoResultError, RemoteEventHandler

__all__ = ["Process", "QtProcess", "ForkedProcess", "ClosedError", "NoResultError"]

class Process(RemoteEventHandler):
    debug: int  # 0, or the color that messages are printed in
    proc: subprocess.Popen[bytes]
    def __init__(
        self,
        name: str | None = None,
        target=None,
        executable: StrPath | None = None,
        copySysPath: bool = True,
        debug: bool = False,
        timeout: float = 20,
        wrapStdout: bool | None = None,
        pyqtapis: Mapping[str, int] | None = None,
    ) -> None: ...
    def join(self, timeout: float | None = 10) -> None: ...
    def debugMsg(self, msg: str, *args: object) -> None: ...

def startEventLoop(name: str, port: int, authkey: bytes, ppid: int, debug: int = False) -> None: ...  # undocumented

class ForkedProcess(RemoteEventHandler):
    hasJoined: bool
    isParent: bool
    forkedProxies: dict[str, Incomplete]
    childPid: int
    def __init__(
        self,
        name: str | None = None,
        target: Callable[[], object] | Literal[0] | None = 0,
        preProxy: Mapping[str, Any] | None = None,
        randomReseed: bool = True,
    ) -> None: ...
    def eventLoop(self) -> None: ...
    def join(self, timeout: float = 10) -> None: ...
    def kill(self) -> None: ...

class RemoteQtEventHandler(RemoteEventHandler):
    def __init__(self, *args, **kwds) -> None: ...
    timer: Incomplete
    def startEventTimer(self) -> None: ...
    # Swallows the base class's `int` return, a genuine LSP violation upstream.
    def processRequests(self) -> None: ...  # type: ignore[override]

class QtProcess(Process):
    def __init__(self, **kwds) -> None: ...
    timer: Incomplete
    def startEventTimer(self) -> None: ...
    def startRequestProcessing(self, interval: float = 0.01) -> None: ...
    def stopRequestProcessing(self) -> None: ...
    # Swallows the base class's `int` return, a genuine LSP violation upstream.
    def processRequests(self) -> None: ...  # type: ignore[override]

def startQtEventLoop(name: str, port: int, authkey: bytes, ppid: int, debug: int = False) -> None: ...  # undocumented

class FileForwarder(threading.Thread):
    input: Incomplete
    output: Incomplete
    lock: threading.Lock
    daemon: bool
    color: int | Literal[False]
    finish: threading.Event
    # `output` is a file, or "stdout"/"stderr" to look up the current `sys` stream on each write.
    def __init__(self, input, output, color: int | Literal[False]) -> None: ...
    def run(self) -> None: ...
