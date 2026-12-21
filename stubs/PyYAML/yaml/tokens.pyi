from typing import ClassVar, TypeAlias

from ._yaml import Mark as _CMark
from .error import Mark

_Mark: TypeAlias = Mark | _CMark
_DirectiveValue: TypeAlias = tuple[int, int] | tuple[str, str] | None

class Token:
    start_mark: _Mark | None
    end_mark: _Mark | None
    def __init__(self, start_mark: _Mark | None, end_mark: _Mark | None) -> None: ...

class DirectiveToken(Token):
    id: ClassVar[str]
    name: str
    value: _DirectiveValue
    def __init__(self, name: str, value: _DirectiveValue, start_mark: _Mark | None, end_mark: _Mark | None) -> None: ...

class DocumentStartToken(Token):
    id: ClassVar[str]

class DocumentEndToken(Token):
    id: ClassVar[str]

class StreamStartToken(Token):
    id: ClassVar[str]
    encoding: str | None
    def __init__(self, start_mark: _Mark | None = None, end_mark: _Mark | None = None, encoding: str | None = None) -> None: ...

class StreamEndToken(Token):
    id: ClassVar[str]

class BlockSequenceStartToken(Token):
    id: ClassVar[str]

class BlockMappingStartToken(Token):
    id: ClassVar[str]

class BlockEndToken(Token):
    id: ClassVar[str]

class FlowSequenceStartToken(Token):
    id: ClassVar[str]

class FlowMappingStartToken(Token):
    id: ClassVar[str]

class FlowSequenceEndToken(Token):
    id: ClassVar[str]

class FlowMappingEndToken(Token):
    id: ClassVar[str]

class KeyToken(Token):
    id: ClassVar[str]

class ValueToken(Token):
    id: ClassVar[str]

class BlockEntryToken(Token):
    id: ClassVar[str]

class FlowEntryToken(Token):
    id: ClassVar[str]

class AliasToken(Token):
    id: ClassVar[str]
    value: str
    def __init__(self, value: str, start_mark: _Mark | None, end_mark: _Mark | None) -> None: ...

class AnchorToken(Token):
    id: ClassVar[str]
    value: str
    def __init__(self, value: str, start_mark: _Mark | None, end_mark: _Mark | None) -> None: ...

class TagToken(Token):
    id: ClassVar[str]
    value: tuple[str | None, str]
    def __init__(self, value: tuple[str | None, str], start_mark: _Mark | None, end_mark: _Mark | None) -> None: ...

class ScalarToken(Token):
    id: ClassVar[str]
    value: str
    plain: bool
    style: str | None
    def __init__(
        self, value: str, plain: bool, start_mark: _Mark | None, end_mark: _Mark | None, style: str | None = None
    ) -> None: ...
