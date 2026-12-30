from collections.abc import Generator
from typing import Any

from . import base

class TreeWalker(base.TreeWalker):
    def __iter__(self): ...
    def tokens(self, event, next) -> Generator[dict[str, Any]]: ...
