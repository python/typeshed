from collections.abc import Iterator
from typing import ClassVar

class DataTableFormula:
    t: ClassVar[str]

    ref: str
    ca: bool
    dt2D: bool
    dtr: bool
    r1: str | None
    r2: str | None
    del1: bool
    del2: bool

    def __init__(
        self,
        ref: str,
        ca: bool = False,
        dt2D: bool = False,
        dtr: bool = False,
        r1: str | None = None,
        r2: str | None = None,
        del1: bool = False,
        del2: bool = False,
        **kw,
    ) -> None: ...
    def __iter__(self) -> Iterator[tuple[str, str]]: ...

class ArrayFormula:
    t: ClassVar[str]
    ref: str
    text: str | None

    def __init__(self, ref: str, text: str | None = None) -> None: ...
    def __iter__(self) -> Iterator[tuple[str, str]]: ...
