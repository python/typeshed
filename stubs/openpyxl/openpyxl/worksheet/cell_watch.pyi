from typing import ClassVar, Literal

from openpyxl.descriptors.base import String
from openpyxl.descriptors.sequence import Sequence
from openpyxl.descriptors.serialisable import Serialisable

class CellWatch(Serialisable):
    tagname: ClassVar[str]
    r: String[Literal[True]]
    def __init__(self, r: str) -> None: ...

class CellWatches(Serialisable):
    tagname: ClassVar[str]
    cellWatch: Sequence[list[CellWatch]]
    __elements__: ClassVar[tuple[str, ...]]
    def __init__(self, cellWatch: list[CellWatch] | tuple[CellWatch, ...] = ()) -> None: ...
