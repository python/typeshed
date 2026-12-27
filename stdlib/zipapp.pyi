from _typeshed import StrPath
from collections.abc import Callable
from pathlib import Path
from typing import BinaryIO

__all__ = ["ZipAppError", "create_archive", "get_interpreter"]

class ZipAppError(ValueError): ...

def create_archive(
    source: StrPath | BinaryIO,
    target: StrPath | BinaryIO | None = None,
    interpreter: str | None = None,
    main: str | None = None,
    filter: Callable[[Path], bool] | None = None,
    compressed: bool = False,
) -> None: ...
def get_interpreter(archive: StrPath | BinaryIO) -> str | None: ...
