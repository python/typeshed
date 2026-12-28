from _typeshed import SupportsWrite
from collections.abc import Iterable
from typing import Any, TypeVar, overload

from pygments.formatter import Formatter
from pygments.style import Style
from pygments.token import _TokenType

__all__ = ["GroffFormatter"]

_T = TypeVar("_T", str, bytes)

class GroffFormatter(Formatter[_T]):
    monospaced: bool
    linenos: bool
    wrap: int
    styles: dict[_TokenType, tuple[str, str]]

    @overload
    def __init__(
        self: GroffFormatter[str],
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
        self: GroffFormatter[bytes],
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
        self: GroffFormatter[bytes],
        *,
        style: type[Style] | str = "default",
        full: bool = False,
        title: str = "",
        encoding: str | None = None,
        outencoding: str,
        **options: Any,  # formatter-specific options
    ) -> None: ...

    def format_unencoded(self, tokensource: Iterable[tuple[_TokenType, str]], outfile: SupportsWrite[str]) -> None: ...
