from _typeshed import BytesPath, StrPath
from typing import overload

def augpath(
    path: StrPath,
    suffix: str = "",
    prefix: str = "",
    ext: str | None = None,
    base: str | None = None,
    dpath: StrPath | None = None,
    multidot: bool = False,
) -> str: ...
def shrinkuser(path: StrPath, home: str = "~") -> str: ...

@overload
def expandpath(path: StrPath) -> str: ...
@overload
def expandpath(path: BytesPath) -> bytes: ...

__all__ = ["augpath", "shrinkuser", "expandpath"]
