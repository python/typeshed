from __future__ import annotations

from typing_extensions import assert_type

from pygments import highlight
from pygments.formatters import GroffFormatter, HtmlFormatter, Terminal256Formatter, TerminalTrueColorFormatter
from pygments.lexer import Lexer


def test_formatter_output_type(lexer: Lexer) -> None:
    assert_type(HtmlFormatter(), HtmlFormatter[str])
    assert_type(HtmlFormatter(encoding="utf-8"), HtmlFormatter[bytes])
    assert_type(HtmlFormatter(outencoding="utf-8"), HtmlFormatter[bytes])
    assert_type(HtmlFormatter(encoding="utf-8", outencoding="utf-16"), HtmlFormatter[bytes])
    assert_type(GroffFormatter(encoding="utf-8", outencoding="utf-16"), GroffFormatter[bytes])
    assert_type(GroffFormatter(encoding=None, outencoding="utf-16"), GroffFormatter[bytes])
    assert_type(HtmlFormatter(linenos=True, style="monokai"), HtmlFormatter[str])
    assert_type(Terminal256Formatter(encoding="utf-8"), Terminal256Formatter[bytes])
    assert_type(TerminalTrueColorFormatter(), TerminalTrueColorFormatter[str])

    assert_type(highlight("x = 1", lexer, HtmlFormatter()), str)
    assert_type(highlight("x = 1", lexer, HtmlFormatter(encoding="utf-8")), bytes)
    assert_type(highlight("x = 1", lexer, GroffFormatter(encoding="utf-8", outencoding="utf-16")), bytes)

    HtmlFormatter(style=1)  # type: ignore[call-overload]
