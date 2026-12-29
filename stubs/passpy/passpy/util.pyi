from .store import Store

from collections.abc import Callable
from typing import Concatenate, TypeVar, ParamSpec

_P = ParamSpec("_P")
_R = TypeVar("_R")

def initialised(func: Callable[Concatenate[Store, _P], _R]) -> Callable[Concatenate[Store, _P], _R]: ...
def trap(path_index: str | int) -> Callable[[Callable[Concatenate[Store, _P], _R]], Callable[Concatenate[Store, _P], _R]]: ...
def gen_password(length: int, symbols: bool = True) -> str: ...
def copy_move(
    src: str, dst: str, force: bool = False, move: bool = False, interactive: bool = False, verbose: bool = False
) -> str | None: ...
