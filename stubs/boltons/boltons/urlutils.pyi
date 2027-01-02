from _typeshed import ConvertibleToInt, MaybeNone, SupportsKeysAndGetItem
from collections.abc import Callable, Container, Iterable, Sequence
from socket import AddressFamily
from typing import Any, Generic, Literal, TypeVar, overload
from typing_extensions import Self

from boltons.dictutils import OrderedMultiDict

_T = TypeVar("_T")
_R = TypeVar("_R")

SCHEME_PORT_MAP: dict[str, int | None]
NO_NETLOC_SCHEMES: set[str]

class URLParseError(ValueError): ...

DEFAULT_ENCODING: str

def to_unicode(obj: object) -> str: ...

# Links that don't match `schemes`, and links without a scheme if `default_scheme` is False,
# are returned as strings, even if `with_text` is False.
@overload
def find_all_links(
    text: str, with_text: Literal[False] = False, default_scheme: str = "https", schemes: tuple[()] = ()
) -> list[URL]: ...
@overload
def find_all_links(
    text: str, with_text: bool = False, default_scheme: str | Literal[False] = "https", schemes: Container[str] = ()
) -> list[URL | str]: ...

def quote_path_part(text: str, full_quote: bool = True) -> str: ...
def quote_query_part(text: str, full_quote: bool = True) -> str: ...
def quote_fragment_part(text: str, full_quote: bool = True) -> str: ...
def quote_userinfo_part(text: str, full_quote: bool = True) -> str: ...
def unquote(string: str, encoding: str | None = "utf-8", errors: str | None = "replace") -> str: ...
def unquote_to_bytes(string: str | bytes) -> bytes: ...
def register_scheme(text: str, uses_netloc: bool | None = None, default_port: ConvertibleToInt | None = None) -> None: ...
def resolve_path_parts(path_parts: Sequence[str]) -> list[str]: ...

class cachedproperty(Generic[_T, _R]):
    __doc__: str | None
    func: Callable[[_T], _R]
    def __init__(self, func: Callable[[_T], _R]) -> None: ...

    @overload
    def __get__(self, obj: None, objtype: type | None = None) -> Self: ...
    @overload
    def __get__(self, obj: _T, objtype: type | None = None) -> _R: ...

class URL:
    # These four are only None if they are left out in `from_parts()`.
    scheme: str | MaybeNone
    username: str | MaybeNone
    password: str | MaybeNone
    host: str | MaybeNone
    family: AddressFamily | None
    port: int | None
    path_parts: Sequence[str]
    fragment: str
    def __init__(self, url: URL | str | bytes = "") -> None: ...
    @classmethod
    def from_parts(
        cls,
        scheme: str | None = None,
        host: str | None = None,
        path_parts: Iterable[str] = (),
        # Values are converted to strings by `to_text()`.
        query_params: SupportsKeysAndGetItem[str, object] | Iterable[tuple[str, object]] = (),
        fragment: str = "",
        port: int | None = None,
        username: str | None = None,
        password: str | None = None,
    ) -> Self: ...
    @cachedproperty
    def query_params(self) -> QueryParamDict: ...
    qp = query_params

    @property
    def path(self) -> str: ...
    @path.setter
    def path(self, path_text: str) -> None: ...

    # If the scheme is unknown, this is the separator found in the URL ("//" or "").
    @property
    def uses_netloc(self) -> bool | str: ...
    @property
    def default_port(self) -> int | None: ...
    def normalize(self, with_case: bool = True) -> None: ...
    def navigate(self, dest: URL | str) -> URL: ...
    def get_authority(self, full_quote: bool = False, with_userinfo: bool = False) -> str: ...
    def to_text(self, full_quote: bool = False) -> str: ...
    def __unicode__(self) -> str: ...
    def __eq__(self, other: object) -> bool: ...
    def __ne__(self, other: object) -> bool: ...

def parse_host(host: str) -> tuple[AddressFamily | None, str]: ...
def parse_url(url_text: str) -> dict[str, Any]: ...  # values are str, int, AddressFamily or None, depending on the key

DEFAULT_PARSED_URL: dict[str, Any]

def parse_qsl(qs: str, keep_blank_values: bool = True, encoding: str = "utf8") -> list[tuple[str, str | None]]: ...

PREV: int
NEXT: int
KEY: int
VALUE: int
SPREV: int
SNEXT: int

OMD = OrderedMultiDict

# Parsed values are strings, or None for a key without a value.
class QueryParamDict(OrderedMultiDict[str, str | Any]):
    @classmethod
    def from_text(cls, query_string: str) -> Self: ...
    def to_text(self, full_quote: bool = False) -> str: ...
