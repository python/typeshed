from _typeshed import FileDescriptorOrPath
from collections.abc import Callable, Mapping
from typing import Any, Literal, TypeAlias, overload

from .spawnbase import _InputRePattern, _Logfile

# Callbacks receive the locals() of run(). They can return a string to send to the child,
# or a true value to stop.
_EventResponse: TypeAlias = str | bytes | Callable[[dict[str, Any]], str | bytes | bool | None]
_Events: TypeAlias = list[tuple[_InputRePattern, _EventResponse]] | dict[_InputRePattern, _EventResponse]

@overload
def run(
    command: str,
    timeout: float | int | None = 30,
    withexitstatus: Literal[False] = False,
    events: _Events | None = None,
    extra_args: object = None,
    logfile: _Logfile | None = None,
    cwd: FileDescriptorOrPath | None = None,
    env: Mapping[str, str] | None = None,
    *,
    encoding: None = None,
    **kwargs,
) -> bytes: ...
@overload
def run(
    command: str,
    timeout: float | int | None = 30,
    withexitstatus: Literal[False] = False,
    events: _Events | None = None,
    extra_args: object = None,
    logfile: _Logfile | None = None,
    cwd: FileDescriptorOrPath | None = None,
    env: Mapping[str, str] | None = None,
    *,
    encoding: str,
    **kwargs,
) -> str: ...
@overload
def run(
    command: str,
    timeout: float | int | None = 30,
    *,
    withexitstatus: Literal[True],
    events: _Events | None = None,
    extra_args: object = None,
    logfile: _Logfile | None = None,
    cwd: FileDescriptorOrPath | None = None,
    env: Mapping[str, str] | None = None,
    encoding: None = None,
    **kwargs,
) -> tuple[bytes, int | None]: ...
@overload
def run(
    command: str,
    timeout: float | int | None = 30,
    *,
    withexitstatus: Literal[True],
    events: _Events | None = None,
    extra_args: object = None,
    logfile: _Logfile | None = None,
    cwd: FileDescriptorOrPath | None = None,
    env: Mapping[str, str] | None = None,
    encoding: str,
    **kwargs,
) -> tuple[str, int | None]: ...
@overload
def run(
    command: str,
    timeout: float | int | None = 30,
    withexitstatus: bool = False,
    events: _Events | None = None,
    extra_args: object = None,
    logfile: _Logfile | None = None,
    cwd: FileDescriptorOrPath | None = None,
    env: Mapping[str, str] | None = None,
    *,
    encoding: str | None = None,
    **kwargs,
) -> bytes | str | tuple[bytes | str, int | None]: ...

@overload
def runu(
    command: str,
    timeout: float | int | None = 30,
    withexitstatus: Literal[False] = False,
    events: _Events | None = None,
    extra_args: object = None,
    logfile: _Logfile | None = None,
    cwd: FileDescriptorOrPath | None = None,
    env: Mapping[str, str] | None = None,
    **kwargs,
) -> str: ...
@overload
def runu(
    command: str,
    timeout: float | int | None = 30,
    *,
    withexitstatus: Literal[True],
    events: _Events | None = None,
    extra_args: object = None,
    logfile: _Logfile | None = None,
    cwd: FileDescriptorOrPath | None = None,
    env: Mapping[str, str] | None = None,
    **kwargs,
) -> tuple[str, int | None]: ...
@overload
def runu(
    command: str,
    timeout: float | int | None = 30,
    withexitstatus: bool = False,
    events: _Events | None = None,
    extra_args: object = None,
    logfile: _Logfile | None = None,
    cwd: FileDescriptorOrPath | None = None,
    env: Mapping[str, str] | None = None,
    **kwargs,
) -> str | tuple[str, int | None]: ...
