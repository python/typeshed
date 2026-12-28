from _typeshed import Incomplete, SupportsWrite
from collections.abc import Iterable
from typing import Any, TypeVar, overload

from pygments.formatter import Formatter
from pygments.style import Style
from pygments.token import _TokenType

_T = TypeVar("_T", str, bytes)

__all__ = ["IRCFormatter"]

class IRCFormatter(Formatter[_T]):
    darkbg: Incomplete
    colorscheme: Incomplete
    linenos: Incomplete

    @overload
    def __init__(
        self: IRCFormatter[str],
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
        self: IRCFormatter[bytes],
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
        self: IRCFormatter[bytes],
        *,
        style: type[Style] | str = "default",
        full: bool = False,
        title: str = "",
        encoding: str | None = None,
        outencoding: str,
        **options: Any,  # formatter-specific options
    ) -> None: ...

    def format_unencoded(self, tokensource: Iterable[tuple[_TokenType, str]], outfile: SupportsWrite[str]) -> None: ...
