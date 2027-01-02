from _typeshed import SupportsKeysAndGetItem
from collections.abc import Iterable
from typing import Any, Literal
from typing_extensions import LiteralString, Self

from jwcrypto.common import JWException, JWSEHeaderParameter, JWSEHeaderRegistry
from jwcrypto.jwa import JWAAlgorithm
from jwcrypto.jwk import JWK, JWKSet

JWSHeaderRegistry: dict[LiteralString, JWSEHeaderParameter]
default_allowed_algs: list[LiteralString]

class InvalidJWSSignature(JWException):
    def __init__(self, message: str | None = None, exception: BaseException | None = None) -> None: ...

class InvalidJWSObject(JWException):
    def __init__(self, message: str | None = None, exception: BaseException | None = None) -> None: ...

class InvalidJWSOperation(JWException):
    def __init__(self, message: str | None = None, exception: BaseException | None = None) -> None: ...

class JWSCore:
    alg: str
    engine: JWAAlgorithm
    key: JWK | JWKSet
    header: dict[str, Any]
    protected: str
    payload: bytes
    def __init__(
        self,
        alg: str,
        key: JWK | JWKSet,
        header: dict[str, Any] | str | None,
        payload: str | bytes,
        algs: list[str] | None = None,
    ) -> None: ...
    def sign(self) -> dict[str, str | bytes]: ...
    def verify(self, signature: bytes) -> Literal[True]: ...

class JWS:
    objects: dict[str, Any]
    verifylog: list[str] | None
    header_registry: JWSEHeaderRegistry
    def __init__(
        self,
        payload: str | bytes | None = None,
        header_registry: (
            SupportsKeysAndGetItem[LiteralString, JWSEHeaderParameter]
            | Iterable[tuple[LiteralString, JWSEHeaderParameter]]
            | None
        ) = None,
    ) -> None: ...

    @property
    def allowed_algs(self) -> list[str]: ...
    @allowed_algs.setter
    def allowed_algs(self, algs: list[str]) -> None: ...

    @property
    def is_valid(self) -> bool: ...
    def verify(self, key: JWK | JWKSet, alg: str | None = None, detached_payload: str | bytes | None = None) -> None: ...
    def deserialize(self, raw_jws: str | bytes, key: JWK | JWKSet | None = None, alg: str | None = None) -> None: ...
    def add_signature(
        self,
        key: JWK,
        alg: str | None = None,
        protected: dict[str, Any] | str | None = None,
        header: dict[str, Any] | str | None = None,
    ) -> None: ...
    def serialize(self, compact: bool = False) -> str: ...
    @property
    def payload(self): ...
    def detach_payload(self) -> None: ...
    @property
    def jose_header(self): ...
    @classmethod
    def from_jose_token(cls, token: str | bytes) -> Self: ...
    def __eq__(self, other: object) -> bool: ...

default_max_signatures: int
