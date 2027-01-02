from collections.abc import Callable
from contextlib import AbstractContextManager
from typing import Any, Protocol, TypeAlias, type_check_only

# Documented as str, bytes, list or dict, or a tuple of these to send multiple arguments,
# but any value that the JSON encoder in use can serialize is accepted.
_Data: TypeAlias = Any
# Sessions hold arbitrary values that the application stores under string keys.
_Session: TypeAlias = dict[str, Any]

# at runtime, socketio.namespace.BaseNamespace, but socketio isn't py.typed
@type_check_only
class _BaseNamespace(Protocol):
    def is_asyncio_based(self) -> bool: ...
    # Returns whatever the user-defined event handler returns.
    def trigger_event(self, event: str, *args: Any) -> Any: ...

# at runtime, socketio.namespace.BaseNamespace, but socketio isn't py.typed
class _Namespace(_BaseNamespace, Protocol):
    def emit(
        self,
        event: str,
        data: _Data = None,
        to: str | list[str] | None = None,
        room: str | list[str] | None = None,
        skip_sid: str | list[str] | None = None,
        namespace: str | None = None,
        callback: Callable[..., object] | None = None,
        ignore_queue: bool = False,
    ) -> None: ...
    def send(
        self,
        data: _Data,
        to: str | list[str] | None = None,
        room: str | list[str] | None = None,
        skip_sid: str | list[str] | None = None,
        namespace: str | None = None,
        callback: Callable[..., object] | None = None,
        ignore_queue: bool = False,
    ) -> None: ...
    # Returns the arbitrary payload that the client acknowledged the event with.
    def call(
        self,
        event: str,
        data: _Data = None,
        to: str | None = None,
        sid: str | None = None,
        namespace: str | None = None,
        timeout: float | int | None = None,  # seconds
        ignore_queue: bool = False,
    ) -> Any: ...
    def enter_room(self, sid: str, room: str, namespace: str | None = None) -> None: ...
    def leave_room(self, sid: str, room: str, namespace: str | None = None) -> None: ...
    def close_room(self, room: str, namespace: str | None = None) -> None: ...
    def rooms(self, sid: str, namespace: str | None = None) -> list[str]: ...
    def get_session(self, sid: str, namespace: str | None = None) -> _Session: ...
    def save_session(self, sid: str, session: _Session, namespace: str | None = None) -> None: ...
    def session(self, sid: str, namespace: str | None = None) -> AbstractContextManager[_Session]: ...
    def disconnect(self, sid: str, namespace: str | None = None) -> None: ...

class Namespace(_Namespace):
    def __init__(self, namespace: str | None = None) -> None: ...
    # Returns whatever the user-defined event handler returns.
    def trigger_event(self, event: str, *args: Any) -> Any: ...
    def emit(  # type: ignore[override]
        self,
        event: str,
        data: _Data = None,
        room: str | list[str] | None = None,
        include_self: bool = True,
        namespace: str | None = None,
        callback: Callable[..., object] | None = None,
    ) -> None: ...
    def send(  # type: ignore[override]
        self,
        data: _Data,
        room: str | list[str] | None = None,
        include_self: bool = True,
        namespace: str | None = None,
        callback: Callable[..., object] | None = None,
    ) -> None: ...
    def close_room(self, room: str, namespace: str | None = None) -> None: ...
