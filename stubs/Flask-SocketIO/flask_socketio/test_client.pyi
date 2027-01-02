from collections.abc import Iterable, Mapping
from typing import Any, TypedDict, type_check_only

from flask import Flask
from flask.testing import FlaskClient
from flask_socketio import SocketIO

@type_check_only
class _Packet(TypedDict):
    name: str
    args: Any
    namespace: str

class SocketIOTestClient:
    def __init__(
        self,
        app: Flask,
        socketio: SocketIO,
        namespace: str | None = None,
        query_string: str | None = None,
        headers: Mapping[str, str] | Iterable[tuple[str, str]] | None = None,
        auth: dict[str, Any] | None = None,  # Values are arbitrary user-supplied authentication data.
        flask_test_client: FlaskClient | None = None,
    ) -> None: ...
    def is_connected(self, namespace: str | None = None) -> bool: ...
    def connect(
        self,
        namespace: str | None = None,
        query_string: str | None = None,
        headers: Mapping[str, str] | Iterable[tuple[str, str]] | None = None,
        auth: dict[str, Any] | None = None,  # Values are arbitrary user-supplied authentication data.
    ) -> None: ...
    def disconnect(self, namespace: str | None = None) -> None: ...
    # Acknowledgements contain arbitrary user-supplied payloads.
    def emit(self, event: str, *args: Any, callback: bool = False, namespace: str | None = None) -> Any | None: ...
    def send(self, data: object, json: bool = False, callback: bool = False, namespace: str | None = None) -> Any | None: ...
    def get_received(self, namespace: str | None = None) -> list[_Packet]: ...
