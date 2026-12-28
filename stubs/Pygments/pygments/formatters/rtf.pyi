from _typeshed import Incomplete, SupportsWrite
from collections.abc import Iterable
from typing import Any, TypeVar, overload

from pygments.formatter import Formatter
from pygments.style import Style
from pygments.token import _TokenType

_T = TypeVar("_T", str, bytes)

__all__ = ["RtfFormatter"]

class RtfFormatter(Formatter[_T]):
    fontface: Incomplete
    fontsize: Incomplete

    @overload
    def __init__(
        self: RtfFormatter[str],
        *,
        style: type[Style] | str = "default",
        full: bool = False,
        title: str = "",
        encoding: None = None,
        outencoding: None = None,
        **options: Any,  # formatter-specific options
    ) -> None: ...
    @overload
    def __init__(
        self: RtfFormatter[bytes],
        *,
        style: type[Style] | str = "default",
        full: bool = False,
        title: str = "",
        encoding: str,
        outencoding: None = None,
        **options: Any,  # formatter-specific options
    ) -> None: ...
    @overload
    def __init__(
        self: RtfFormatter[bytes],
        *,
        style: type[Style] | str = "default",
        full: bool = False,
        title: str = "",
        encoding: str | None = None,
        outencoding: str,
        **options: Any,  # formatter-specific options
    ) -> None: ...

    @staticmethod
    def hex_to_rtf_color(hex_color: str) -> str: ...
    def format_unencoded(self, tokensource: Iterable[tuple[_TokenType, str]], outfile: SupportsWrite[str]) -> None: ...
