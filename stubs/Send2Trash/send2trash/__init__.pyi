from _typeshed import StrOrBytesPath
from collections.abc import Iterable

from .exceptions import TrashPermissionError as TrashPermissionError

def send2trash(paths: StrOrBytesPath | Iterable[StrOrBytesPath]) -> None: ...
