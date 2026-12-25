from _typeshed import Incomplete
from typing import Literal, overload

algorithms_table: Incomplete
salted_table: Incomplete

# HASHED_NONE ("PLAIN") and None return the encoded value without hashing it
@overload
def hashed(  # type: ignore[overload-overlap]
    algorithm: Literal["PLAIN"] | None, value: str | bytes, salt: bytes | None = None, raw: bool = False, encoding: str = "utf-8"
) -> bytes: ...
@overload
def hashed(
    algorithm: str, value: str | bytes, salt: bytes | None = None, raw: Literal[False] = False, encoding: str = "utf-8"
) -> str: ...
@overload
def hashed(algorithm: str, value: str | bytes, salt: bytes | None, raw: Literal[True], encoding: str = "utf-8") -> bytes: ...
@overload
def hashed(
    algorithm: str, value: str | bytes, salt: bytes | None = None, *, raw: Literal[True], encoding: str = "utf-8"
) -> bytes: ...
@overload
def hashed(
    algorithm: str, value: str | bytes, salt: bytes | None = None, raw: bool = False, encoding: str = "utf-8"
) -> str | bytes: ...
