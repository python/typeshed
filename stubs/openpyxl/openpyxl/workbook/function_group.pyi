from _typeshed import ConvertibleToInt
from typing import ClassVar, Literal

from openpyxl.descriptors.base import Integer, String
from openpyxl.descriptors.sequence import Sequence
from openpyxl.descriptors.serialisable import Serialisable

class FunctionGroup(Serialisable):
    tagname: ClassVar[str]
    name: String[Literal[False]]
    def __init__(self, name: str) -> None: ...

class FunctionGroupList(Serialisable):
    tagname: ClassVar[str]
    builtInGroupCount: Integer[Literal[True]]
    functionGroup: Sequence[list[FunctionGroup]]
    __elements__: ClassVar[tuple[str, ...]]
    def __init__(
        self, builtInGroupCount: ConvertibleToInt | None = 16, functionGroup: list[FunctionGroup] | tuple[FunctionGroup, ...] = ()
    ) -> None: ...
