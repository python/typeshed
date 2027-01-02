from _typeshed import SupportsRead
from collections.abc import Callable
from re import Pattern
from typing import Final, TypeAlias

from yaml.error import Mark, YAMLError

_ReadStream: TypeAlias = str | bytes | SupportsRead[str] | SupportsRead[bytes]

class ReaderError(YAMLError):
    name: object
    character: int | bytes
    position: int
    encoding: str
    reason: str
    def __init__(self, name: object, position: int, character: int | bytes, encoding: str, reason: str) -> None: ...

class Reader:
    name: object
    stream: SupportsRead[str] | SupportsRead[bytes] | None
    stream_pointer: int
    eof: bool
    buffer: str
    pointer: int
    raw_buffer: bytes | str | None
    raw_decode: Callable[[bytes, str, bool], tuple[str, int]] | None
    encoding: str | None
    index: int
    line: int
    column: int
    def __init__(self, stream: _ReadStream) -> None: ...
    def peek(self, index: int = 0) -> str: ...
    def prefix(self, length: int = 1) -> str: ...
    def forward(self, length: int = 1) -> None: ...
    def get_mark(self) -> Mark: ...
    def determine_encoding(self) -> None: ...
    NON_PRINTABLE: Final[Pattern[str]]
    def check_printable(self, data: str) -> None: ...
    def update(self, length: int) -> None: ...
    def update_raw(self, size: int = 4096) -> None: ...

__all__ = ["Reader", "ReaderError"]
