from _typeshed import Incomplete
from typing import Final

import _win32typing
from win32.lib.pywintypes import error as error

def GetNamedPipeHandleState(
    hPipe: int, bGetCollectionData=..., /
) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete, str]: ...
def SetNamedPipeHandleState(
    hPipe: int, Mode: int, MaxCollectionCount: Incomplete | None, CollectDataTimeout: Incomplete | None, /
) -> None: ...
def ConnectNamedPipe(hPipe: int | _win32typing.PyHANDLE, overlapped: _win32typing.PyOVERLAPPED | None = ..., /) -> int: ...
def TransactNamedPipe(
    pipeName,
    writeData: str,
    buffer_bufSize: _win32typing.PyOVERLAPPEDReadBuffer,
    overlapped: _win32typing.PyOVERLAPPED | None = ...,
    /,
) -> str: ...
def CallNamedPipe(pipeName, data: str, bufSize, timeOut, /) -> str: ...
def CreatePipe(sa: _win32typing.PySECURITY_ATTRIBUTES, nSize: int, /) -> tuple[int, int]: ...
def FdCreatePipe(sa: _win32typing.PySECURITY_ATTRIBUTES, nSize, mode, /) -> tuple[Incomplete, Incomplete]: ...
def CreateNamedPipe(
    pipeName: str,
    openMode: int,
    pipeMode: int,
    nMaxInstances: int,
    nOutBufferSize: int,
    nInBufferSize: int,
    nDefaultTimeOut: int,
    sa: _win32typing.PySECURITY_ATTRIBUTES | None,
    /,
) -> _win32typing.PyHANDLE: ...
def DisconnectNamedPipe(hFile: int, /) -> None: ...
def GetOverlappedResult(hFile: int, overlapped: _win32typing.PyOVERLAPPED, bWait: int | bool, /) -> int: ...
def WaitNamedPipe(pipeName: str, timeout: int, /) -> None: ...
def GetNamedPipeInfo(hNamedPipe: int, /) -> tuple[int, int, int, int]: ...
def PeekNamedPipe(hPipe: int | _win32typing.PyHANDLE, size: int, /) -> tuple[bytes, int, int]: ...
def GetNamedPipeClientProcessId(hPipe: int, /): ...
def GetNamedPipeServerProcessId(hPipe: int, /): ...
def GetNamedPipeClientSessionId(hPipe: int, /): ...
def GetNamedPipeServerSessionId(hPipe: int, /): ...
def popen(cmdstring: str, mode: str, /): ...
def popen2(*args): ...  # incomplete
def popen3(*args): ...  # incomplete
def popen4(*args): ...  # incomplete

PIPE_ACCESS_DUPLEX: Final = 0x00000003
PIPE_ACCESS_INBOUND: Final = 0x00000001
PIPE_ACCESS_OUTBOUND: Final = 0x00000002
PIPE_TYPE_BYTE: Final = 0x00000000
PIPE_TYPE_MESSAGE: Final = 0x00000004
PIPE_READMODE_BYTE: Final = 0x00000000
PIPE_READMODE_MESSAGE: Final = 0x00000002
PIPE_WAIT: Final = 0x00000000
PIPE_NOWAIT: Final = 0x00000001
NMPWAIT_NOWAIT: Final = 0x00000001
NMPWAIT_WAIT_FOREVER: Final = 0xFFFFFFFF
NMPWAIT_USE_DEFAULT_WAIT: Final = 0x00000000
PIPE_UNLIMITED_INSTANCES: Final = 255
PIPE_ACCEPT_REMOTE_CLIENTS: Final = 0x00000000
PIPE_REJECT_REMOTE_CLIENTS: Final = 0x00000008
FILE_FLAG_FIRST_PIPE_INSTANCE: Final = 0x00080000
UNICODE: Final = 1
