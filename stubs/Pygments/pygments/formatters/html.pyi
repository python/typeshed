from _typeshed import Incomplete, SupportsWrite
from collections.abc import Iterable
from typing import Any, TypeVar, overload

from pygments.formatter import Formatter
from pygments.style import Style
from pygments.token import _TokenType

_T = TypeVar("_T", str, bytes)

__all__ = ["HtmlFormatter"]

class HtmlFormatter(Formatter[_T]):
    title: Incomplete
    nowrap: Incomplete
    noclasses: Incomplete
    classprefix: Incomplete
    cssclass: Incomplete
    cssstyles: Incomplete
    prestyles: Incomplete
    cssfile: Incomplete
    noclobber_cssfile: Incomplete
    tagsfile: Incomplete
    tagurlformat: Incomplete
    filename: Incomplete
    wrapcode: Incomplete
    span_element_openers: Incomplete
    linenos: int
    linenostart: Incomplete
    linenostep: Incomplete
    linenospecial: Incomplete
    nobackground: Incomplete
    lineseparator: Incomplete
    lineanchors: Incomplete
    linespans: Incomplete
    anchorlinenos: Incomplete
    hl_lines: Incomplete

    @overload
    def __init__(
        self: HtmlFormatter[str],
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
        self: HtmlFormatter[bytes],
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
        self: HtmlFormatter[bytes],
        *,
        style: type[Style] | str = "default",
        full: bool = False,
        title: str = "",
        encoding: str | None = None,
        outencoding: str,
        **options: Any,  # formatter-specific options
    ) -> None: ...

    def get_style_defs(self, arg=None): ...
    def get_token_style_defs(self, arg=None): ...
    def get_background_style_defs(self, arg=None): ...
    def get_linenos_style_defs(self): ...
    def get_css_prefix(self, arg): ...
    def wrap(self, source): ...
    def format_unencoded(self, tokensource: Iterable[tuple[_TokenType, str]], outfile: SupportsWrite[str]) -> None: ...
