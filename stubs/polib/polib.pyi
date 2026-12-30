from _typeshed import StrOrBytesPath
from collections.abc import Callable
from io import BufferedReader, BytesIO, TextIOWrapper
from typing import Final, Generic, Literal, SupportsIndex, TypeVar, overload

_TB = TypeVar("_TB", bound=_BaseEntry)
_TP = TypeVar("_TP", bound=POFile)
_TM = TypeVar("_TM", bound=MOFile)

default_encoding: str = "utf-8"

@overload
def pofile(
    pofile: StrOrBytesPath,
    *,
    klass: type[_TP],
    wrapwidth: int = 78,
    encoding: str | None = None,
    check_for_duplicates: bool = False,
) -> _TP: ...
@overload
def pofile(
    pofile: StrOrBytesPath, *, wrapwidth: int = 78, encoding: str | None = None, check_for_duplicates: bool = False
) -> POFile: ...

@overload
def mofile(
    mofile: StrOrBytesPath,
    *,
    klass: type[_TM],
    wrapwidth: int = 78,
    encoding: str | None = None,
    check_for_duplicates: bool = False,
) -> _TM: ...
@overload
def mofile(
    mofile: StrOrBytesPath, *, wrapwidth: int = 78, encoding: str | None = None, check_for_duplicates: bool = False
) -> MOFile: ...

def detect_encoding(file: StrOrBytesPath, binary_mode: bool = ...) -> str: ...
def escape(st: str) -> str: ...
def unescape(st: str) -> str: ...

class _BaseFile(list[_TB]):
    fpath: StrOrBytesPath | None
    wrapwidth: int
    encoding: str
    check_for_duplicates: bool
    header: str
    metadata: dict[str, str]
    metadata_is_fuzzy: bool
    def __init__(
        self,
        *,
        pofile: StrOrBytesPath | None = None,
        fpath: StrOrBytesPath | None = None,
        wrapwidth: int = 78,
        encoding: str = ...,
        check_for_duplicates: bool = False,
    ) -> None: ...
    def __unicode__(self) -> str: ...
    def __contains__(self, entry: _TB) -> bool: ...  # type: ignore[override]  # AttributeError otherwise
    def __eq__(self, other: object) -> bool: ...
    def append(self, entry: _TB) -> None: ...
    def insert(self, index: SupportsIndex, entry: _TB) -> None: ...
    def metadata_as_entry(self) -> POEntry: ...
    def save(self, fpath: StrOrBytesPath | None = ..., repr_method: str = ..., newline: str | None = ...) -> None: ...
    def find(
        self, st: str, by: str = ..., include_obsolete_entries: bool = ..., msgctxt: str | Literal[False] | None = ...
    ) -> _TB | None: ...
    def ordered_metadata(self) -> list[tuple[str, str]]: ...
    def to_binary(self) -> bytes: ...

class POFile(_BaseFile[POEntry]):
    def __unicode__(self) -> str: ...
    def save_as_mofile(self, fpath: StrOrBytesPath) -> None: ...
    def percent_translated(self) -> int: ...
    def translated_entries(self) -> list[POEntry]: ...
    def untranslated_entries(self) -> list[POEntry]: ...
    def fuzzy_entries(self) -> list[POEntry]: ...
    def obsolete_entries(self) -> list[POEntry]: ...
    def merge(self, refpot: POFile) -> None: ...

class MOFile(_BaseFile[MOEntry]):
    MAGIC: Final[int]
    MAGIC_SWAPPED: Final[int]

    magic_number: int | None
    version: int

    def __init__(
        self,
        *,
        pofile: StrOrBytesPath | None = None,
        fpath: StrOrBytesPath | None = None,
        wrapwidth: int = 78,
        encoding: str = ...,
        check_for_duplicates: bool = False,
    ) -> None: ...
    def save_as_pofile(self, fpath: StrOrBytesPath) -> None: ...
    def save(self, fpath: StrOrBytesPath | None = ...) -> None: ...  # type: ignore[override]  # binary file does not allow argument repr_method
    def percent_translated(self) -> int: ...
    def translated_entries(self) -> list[MOEntry]: ...
    def untranslated_entries(self) -> list[MOEntry]: ...
    def fuzzy_entries(self) -> list[MOEntry]: ...
    def obsolete_entries(self) -> list[MOEntry]: ...

class _BaseEntry:
    msgid: str
    msgstr: str
    msgid_plural: str
    msgstr_plural: dict[int, str]
    msgctxt: str | None
    obsolete: bool
    encoding: str
    def __init__(
        self,
        *,
        msgid: str = "",
        msgstr: str = "",
        msgid_plural: str = "",
        msgstr_plural: dict[int, str] = {},
        msgctxt: str | None = None,
        obsolete: bool = False,
        encoding: str = ...,
    ) -> None: ...
    def __unicode__(self, wrapwidth: int = ...) -> str: ...
    def __eq__(self, other: object) -> bool: ...
    @property
    def msgid_with_context(self) -> str: ...

class POEntry(_BaseEntry):
    comment: str
    tcomment: str
    occurrences: list[tuple[str, str]]
    flags: list[str]
    previous_msgctxt: str | None
    previous_msgid: str | None
    previous_msgid_plural: str | None
    linenum: int | None
    def __init__(
        self,
        *,
        msgid: str = "",
        msgstr: str = "",
        msgid_plural: str = "",
        msgstr_plural: dict[int, str] = {},
        msgctxt: str | None = None,
        obsolete: bool = False,
        encoding: str = ...,
        comment: str = ...,
        tcomment: str = ...,
        occurrences: list[tuple[str, str]] = [],
        flags: list[str] = [],
        previous_msgctxt: str | None = None,
        previous_msgid: str | None = None,
        previous_msgid_plural: str | None = None,
        linenum: int | None = None,
    ) -> None: ...
    def __unicode__(self, wrapwidth: int = ...) -> str: ...
    def __cmp__(self, other: POEntry) -> int: ...
    def __gt__(self, other: POEntry) -> bool: ...
    def __lt__(self, other: POEntry) -> bool: ...
    def __ge__(self, other: POEntry) -> bool: ...
    def __le__(self, other: POEntry) -> bool: ...
    def __eq__(self, other: POEntry) -> bool: ...  # type: ignore[override]
    def __ne__(self, other: POEntry) -> bool: ...  # type: ignore[override]
    def translated(self) -> bool: ...
    def merge(self, other: POEntry) -> None: ...

    @property
    def fuzzy(self) -> bool: ...
    @fuzzy.setter
    def fuzzy(self, value: bool) -> None: ...

    @property
    def msgid_with_context(self) -> str: ...
    def __hash__(self) -> int: ...

class MOEntry(_BaseEntry):
    comment: str
    tcomment: str
    occurrences: list[tuple[str, str]]
    flags: list[str]
    previous_msgctxt: str | None
    previous_msgid: str | None
    previous_msgid_plural: str | None
    def __init__(
        self,
        *,
        msgid: str = "",
        msgstr: str = "",
        msgid_plural: str = "",
        msgstr_plural: dict[int, str] = {},
        msgctxt: str | None = None,
        obsolete: bool = False,
        encoding: str = ...,
    ) -> None: ...
    def __hash__(self) -> int: ...

class _POFileParser(Generic[_TP]):
    fhandle: list[str] | TextIOWrapper
    instance: _TP
    transitions: dict[tuple[str, str], tuple[Callable[[], bool], str]]
    current_line: int
    current_entry: POEntry
    current_state: str
    current_token: str | None
    msgstr_index: int
    entry_obsolete: int
    def __init__(self, pofile: StrOrBytesPath, *, encoding: str = ..., check_for_duplicates: bool = False) -> None: ...
    def parse(self) -> _TP: ...
    def add(self, symbol: str, states: list[str], next_state: str) -> None: ...
    def process(self, symbol: str) -> None: ...
    def handle_he(self) -> bool: ...
    def handle_tc(self) -> bool: ...
    def handle_gc(self) -> bool: ...
    def handle_oc(self) -> bool: ...
    def handle_fl(self) -> bool: ...
    def handle_pp(self) -> bool: ...
    def handle_pm(self) -> bool: ...
    def handle_pc(self) -> bool: ...
    def handle_ct(self) -> bool: ...
    def handle_mi(self) -> bool: ...
    def handle_mp(self) -> bool: ...
    def handle_ms(self) -> bool: ...
    def handle_mx(self) -> bool: ...
    def handle_mc(self) -> bool: ...

class _MOFileParser(Generic[_TM]):
    fhandle: BufferedReader | BytesIO
    instance: _TM
    def __init__(
        self,
        mofile: StrOrBytesPath,
        *,
        klass: type[MOFile] = MOFile,  # noqa: Y011
        encoding: str = ...,
        check_for_duplicates: bool = False,
    ) -> None: ...
    def __del__(self) -> None: ...
    def parse(self) -> _TM: ...

__all__ = [
    "pofile",
    "POFile",
    "POEntry",
    "mofile",
    "MOFile",
    "MOEntry",
    "default_encoding",
    "escape",
    "unescape",
    "detect_encoding",
]
