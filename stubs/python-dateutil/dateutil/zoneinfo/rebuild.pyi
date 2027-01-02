from _typeshed import StrOrBytesPath, Unused
from collections.abc import Iterable
from typing_extensions import deprecated

from ..zoneinfo import _MetadataType

__all__ = ["rebuild", "RebuildDeprecationWarning"]

class RebuildDeprecationWarning(FutureWarning): ...

@deprecated("rebuild() no longer does anything, since dateutil no longer ships a zoneinfo tarball.")
def rebuild(
    filename: StrOrBytesPath,
    tag: Unused | None = None,
    format: str = "gz",
    zonegroups: Iterable[str] = [],
    metadata: _MetadataType | None = None,
) -> None: ...
