from _typeshed import StrOrBytesPath
from collections.abc import Iterable

# Should be consistent with `__init__.py`
def preprocess_paths(paths: StrOrBytesPath | Iterable[StrOrBytesPath]) -> list[str | bytes]: ...
