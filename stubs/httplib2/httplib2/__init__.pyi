import builtins
import email.message
import http.client
import re
from _ssl import _PasswordType
from _typeshed import ConvertibleToFloat, ConvertibleToInt, Incomplete, MaybeNone, ReadableBuffer, StrOrBytesPath
from collections.abc import Callable, Generator, Sequence, Set as AbstractSet
from ssl import TLSVersion, _SSLMethod
from typing import Any, ClassVar, Final, Literal, Protocol, TypeAlias, TypeVar, overload, type_check_only
from typing_extensions import Self

from .error import *

_T = TypeVar("_T", default=str)
_R = TypeVar("_R")
_D = TypeVar("_D")

_ProxyInfoFactory: TypeAlias = Callable[[Literal["http", "https"]], ProxyInfo | None]

__author__: Final[str]
__copyright__: Final[str]
__contributors__: Final[list[str]]
__license__: Final[str]
__version__: Final[str]
__all__ = [
    "debuglevel",
    "FailedToDecompressContent",
    "Http",
    "HttpLib2Error",
    "ProxyInfo",
    "RedirectLimit",
    "RedirectMissingLocation",
    "Response",
    "RETRIES",
    "UnimplementedDigestAuthOptionError",
    "UnimplementedHmacDigestAuthOptionError",
]

def has_timeout(timeout: float | int | None) -> bool: ...

debuglevel: Final[int]
RETRIES: Final[int]
DEFAULT_MAX_REDIRECTS: Final[int]
HOP_BY_HOP: Final[list[str]]
SAFE_METHODS: Final[tuple[str, ...]]
REDIRECT_CODES: Final[frozenset[int]]
CA_CERTS: Final[str]
DEFAULT_TLS_VERSION: Final[_SSLMethod]
URI: Final[re.Pattern[str]]

def parse_uri(uri: str) -> tuple[str | MaybeNone, str | MaybeNone, str | MaybeNone, str | MaybeNone, str | MaybeNone]: ...
def urlnorm(uri: str) -> tuple[str | MaybeNone, str | MaybeNone, str | MaybeNone, str | MaybeNone]: ...

re_url_scheme: Final[re.Pattern[str]]
re_unsafe: Final[re.Pattern[str]]

def safename(filename: str | bytes) -> str: ...

NORMALIZE_SPACE: Final[re.Pattern[str]]
USE_WWW_AUTH_STRICT_PARSING: Final[int]

class Authentication:
    path: Incomplete
    host: Incomplete
    credentials: Incomplete
    http: Incomplete
    def __init__(self, credentials, host, request_uri: str, headers, response, content, http) -> None: ...
    def depth(self, request_uri: str) -> int: ...
    def inscope(self, host: str, request_uri: str) -> bool: ...
    def request(self, method, request_uri, headers, content) -> None: ...
    def response(self, response, content) -> bool: ...
    def __eq__(self, auth: object) -> bool: ...
    def __ne__(self, auth: object) -> bool: ...
    def __lt__(self, auth: object) -> bool: ...
    def __gt__(self, auth: object) -> bool: ...
    def __le__(self, auth: object) -> bool: ...
    def __ge__(self, auth: object) -> bool: ...
    def __bool__(self) -> bool: ...

class BasicAuthentication(Authentication):
    def __init__(self, credentials, host, request_uri, headers, response, content, http) -> None: ...
    def request(self, method, request_uri, headers, content) -> None: ...

class DigestAuthentication(Authentication):
    challenge: Incomplete
    A1: Incomplete
    def __init__(self, credentials, host, request_uri, headers, response, content, http) -> None: ...
    def request(self, method, request_uri, headers, content, cnonce=None): ...
    def response(self, response, content) -> bool: ...

class HmacDigestAuthentication(Authentication):
    challenge: Incomplete
    hashmod: Incomplete
    pwhashmod: Incomplete
    key: Incomplete
    __author__: ClassVar[str]
    def __init__(self, credentials, host, request_uri, headers, response, content, http) -> None: ...
    def request(self, method, request_uri, headers, content) -> None: ...
    def response(self, response, content) -> bool: ...

class WsseAuthentication(Authentication):
    def __init__(self, credentials, host, request_uri, headers, response, content, http) -> None: ...
    def request(self, method, request_uri, headers, content) -> None: ...

class GoogleLoginAuthentication(Authentication):
    Auth: str
    def __init__(self, credentials, host, request_uri, headers, response, content, http) -> None: ...
    def request(self, method, request_uri, headers, content) -> None: ...

@type_check_only
class _Cache(Protocol):
    def get(self, key: str, /) -> bytes | None: ...
    def set(self, key: str, value: bytes, /) -> object: ...
    def delete(self, key: str, /) -> object: ...

class FileCache:
    cache: Incomplete
    safe: Incomplete
    def __init__(self, cache, safe=...) -> None: ...
    def get(self, key: str | bytes) -> bytes | None: ...
    def set(self, key: str | bytes, value: ReadableBuffer) -> None: ...
    def delete(self, key: str | bytes) -> None: ...

class Credentials:
    credentials: Incomplete
    def __init__(self) -> None: ...
    def add(self, name, password, domain: str = "") -> None: ...
    def clear(self) -> None: ...
    def iter(self, domain) -> Generator[tuple[str, str]]: ...

class KeyCerts(Credentials):
    def add(self, key, cert, domain, password) -> None: ...  # type: ignore[override]
    def iter(self, domain) -> Generator[tuple[str, str, str]]: ...  # type: ignore[override]

class AllHosts: ...

class ProxyInfo:
    bypass_hosts: Sequence[str] | type[AllHosts]
    proxy_type: int
    proxy_host: str | None
    proxy_port: int | None
    proxy_rdns: bool
    proxy_user: str | None
    proxy_pass: str | None
    proxy_headers: Incomplete | None  # stored but never sent by httplib2
    def __init__(
        self,
        proxy_type: int,
        proxy_host: str | None,
        proxy_port: int | None,
        proxy_rdns: bool = True,
        proxy_user: str | bytes | None = None,
        proxy_pass: str | bytes | None = None,
        proxy_headers=None,
    ) -> None: ...
    def astuple(self) -> tuple[int, str | None, int | None, bool, str | None, str | None, Incomplete | None]: ...
    def isgood(self) -> bool | None: ...  # None if PySocks is not installed
    def applies_to(self, hostname: str) -> bool: ...
    def bypass_host(self, hostname: str) -> bool: ...

def proxy_info_from_environment(method: Literal["http", "https"] = "http") -> ProxyInfo | None: ...
def proxy_info_from_url(url: str, method: Literal["http", "https"] = "http", noproxy: str | None = None) -> ProxyInfo: ...

class HTTPConnectionWithTimeout(http.client.HTTPConnection):
    proxy_info: ProxyInfo | None
    def __init__(
        self,
        host: str,
        port: int | None = None,
        timeout: float | int | None = None,
        proxy_info: ProxyInfo | _ProxyInfoFactory | None = None,
    ) -> None: ...
    def connect(self) -> None: ...

class HTTPSConnectionWithTimeout(http.client.HTTPSConnection):
    disable_ssl_certificate_validation: bool
    ca_certs: StrOrBytesPath | None
    proxy_info: ProxyInfo | None
    key_file: StrOrBytesPath | None
    cert_file: StrOrBytesPath | None
    key_password: _PasswordType | None
    def __init__(
        self,
        host: str,
        port: int | None = None,
        key_file: StrOrBytesPath | None = None,
        cert_file: StrOrBytesPath | None = None,
        timeout: float | int | None = None,
        proxy_info: ProxyInfo | _ProxyInfoFactory | None = None,
        ca_certs: StrOrBytesPath | None = None,
        disable_ssl_certificate_validation: bool = False,
        tls_maximum_version: TLSVersion | str | None = None,
        tls_minimum_version: TLSVersion | str | None = None,
        key_password: _PasswordType | None = None,
    ) -> None: ...
    def connect(self) -> None: ...

SCHEME_TO_CONNECTION: Final[dict[Literal["http", "https"], type[http.client.HTTPConnection]]]

class Http:
    proxy_info: ProxyInfo | _ProxyInfoFactory | None
    ca_certs: StrOrBytesPath | None
    disable_ssl_certificate_validation: bool
    tls_maximum_version: TLSVersion | str | None
    tls_minimum_version: TLSVersion | str | None
    connections: dict[str, http.client.HTTPConnection]
    cache: _Cache | None
    credentials: Credentials
    certificates: KeyCerts
    authorizations: list[Authentication]
    follow_redirects: bool
    redirect_codes: AbstractSet[int]
    optimistic_concurrency_methods: list[str]
    safe_methods: list[str]
    follow_all_redirects: bool
    ignore_etag: bool
    force_exception_to_status_code: bool
    timeout: float | int | None
    forward_authorization_headers: bool
    limit_kwargs: dict[str, float | int]
    def __init__(
        self,
        cache: str | _Cache | None = None,
        timeout: float | int | None = None,
        proxy_info: ProxyInfo | _ProxyInfoFactory | None = ...,
        ca_certs: StrOrBytesPath | None = None,
        disable_ssl_certificate_validation: bool = False,
        tls_maximum_version: TLSVersion | str | None = None,
        tls_minimum_version: TLSVersion | str | None = None,
        decode_limit_hard: ConvertibleToInt | None = None,
        decode_limit_safe: ConvertibleToInt | None = None,
        decode_limit_ratio: ConvertibleToFloat | None = None,
        decode_limit_chunk: ConvertibleToInt | None = None,
    ) -> None: ...
    def close(self) -> None: ...
    def add_credentials(self, name, password, domain: str = "") -> None: ...
    def add_certificate(self, key, cert, domain, password=None) -> None: ...
    def clear_credentials(self) -> None: ...
    def request(self, uri, method: str = "GET", body=None, headers=None, redirections=5, connection_type=None): ...

class Response(dict[str, str | _T]):
    fromcache: bool
    version: int
    status: int
    reason: str
    previous: Response[_T] | None
    def __init__(self, info: http.client.HTTPResponse | email.message.Message | builtins.dict[str, _T]) -> None: ...
    @property
    def dict(self) -> Self: ...

@overload
def try_value_or_env(
    to: type[_R], value: Any, env_key: str, default: None = None  # `value` type depends on what `to()` can convert
) -> _R | None: ...
@overload
def try_value_or_env(
    to: type[_R], value: Any, env_key: str, default: _D = ...  # `value` type depends on what `to()` can convert
) -> _R | _D: ...
