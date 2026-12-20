from typing import ClassVar, Literal

from openpyxl.descriptors.base import String
from openpyxl.descriptors.sequence import Sequence
from openpyxl.descriptors.serialisable import Serialisable

class CustomProperty(Serialisable):
    tagname: ClassVar[str]
    name: String[Literal[False]]
    def __init__(self, name: str) -> None: ...

class CustomProperties(Serialisable):
    tagname: ClassVar[str]
    customPr: Sequence[list[CustomProperty]]
    __elements__: ClassVar[tuple[str, ...]]
    def __init__(self, customPr: list[CustomProperty] | tuple[CustomProperty, ...] = ()) -> None: ...
