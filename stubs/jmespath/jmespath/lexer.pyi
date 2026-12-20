from collections.abc import Iterator
from typing import Any, ClassVar, Literal, TypeAlias, TypedDict, type_check_only

from jmespath.exceptions import EmptyExpressionError as EmptyExpressionError, LexerError as LexerError

@type_check_only
class _Token(TypedDict):
    start: int
    end: int

@type_check_only
class _NumberToken(_Token):
    type: Literal["number"]
    value: int

@type_check_only
class _LiteralToken(_Token):
    type: Literal["literal"]
    value: str | int | float | bool | list[Any] | dict[str, Any] | None

@type_check_only
class _StringToken(_Token):
    type: Literal[
        "and",
        "colon",
        "comma",
        "current",
        "dot",
        "eof",
        "eq",
        "expref",
        "filter",
        "flatten",
        "gt",
        "gte",
        "lbrace",
        "lbracket",
        "lparen",
        "lt",
        "lte",
        "ne",
        "not",
        "or",
        "pipe",
        "quoted_identifier",
        "rbrace",
        "rbracket",
        "rparen",
        "star",
        "unquoted_identifier",
    ]
    value: str

_LexerTokenizeResult: TypeAlias = _NumberToken | _LiteralToken | _StringToken

class Lexer:
    START_IDENTIFIER: ClassVar[set[str]]
    VALID_IDENTIFIER: ClassVar[set[str]]
    VALID_NUMBER: ClassVar[set[str]]
    WHITESPACE: ClassVar[set[str]]
    SIMPLE_TOKENS: ClassVar[dict[str, str]]
    def tokenize(self, expression: str) -> Iterator[_LexerTokenizeResult]: ...
