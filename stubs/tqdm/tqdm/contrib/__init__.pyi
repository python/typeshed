from _typeshed import Incomplete
from collections.abc import Callable, Generator, Iterable
from typing import Any, TypeVar, overload

from ..utils import ObjectWrapper

__all__ = ["tenumerate", "tzip", "tmap"]

_T = TypeVar("_T")
_T1 = TypeVar("_T1")
_T2 = TypeVar("_T2")
_T3 = TypeVar("_T3")
_T4 = TypeVar("_T4")
_T5 = TypeVar("_T5")

class DummyTqdmFile(ObjectWrapper):
    def __init__(self, wrapped) -> None: ...
    def write(self, x, nolock: bool = False) -> None: ...
    def __del__(self) -> None: ...

def tenumerate(iterable, start: int = 0, total=None, tqdm_class: type[Incomplete] = ..., **tqdm_kwargs): ...

@overload
def tzip(
    iter1: Iterable[_T1], *, tqdm_class: Callable[..., Iterable[Incomplete]] = ..., **tqdm_kwargs
) -> Generator[tuple[_T1]]: ...
@overload
def tzip(
    iter1: Iterable[_T1], iter2: Iterable[_T2], /, *, tqdm_class: Callable[..., Iterable[Incomplete]] = ..., **tqdm_kwargs
) -> Generator[tuple[_T1, _T2]]: ...
@overload
def tzip(
    iter1: Iterable[_T1],
    iter2: Iterable[_T2],
    iter3: Iterable[_T3],
    /,
    *,
    tqdm_class: Callable[..., Iterable[Incomplete]] = ...,
    **tqdm_kwargs,
) -> Generator[tuple[_T1, _T2, _T3]]: ...
@overload
def tzip(
    iter1: Iterable[_T1],
    iter2: Iterable[_T2],
    iter3: Iterable[_T3],
    iter4: Iterable[_T4],
    /,
    *,
    tqdm_class: Callable[..., Iterable[Incomplete]] = ...,
    **tqdm_kwargs,
) -> Generator[tuple[_T1, _T2, _T3, _T4]]: ...
@overload
def tzip(
    iter1: Iterable[_T1],
    iter2: Iterable[_T2],
    iter3: Iterable[_T3],
    iter4: Iterable[_T4],
    iter5: Iterable[_T5],
    /,
    *,
    tqdm_class: Callable[..., Iterable[Incomplete]] = ...,
    **tqdm_kwargs,
) -> Generator[tuple[_T1, _T2, _T3, _T4, _T5]]: ...
@overload
def tzip(
    iter1: Iterable[Any], *iter2plus: Iterable[Any], tqdm_class: Callable[..., Iterable[Incomplete]] = ..., **tqdm_kwargs
) -> Generator[tuple[Any, ...]]: ...  # See previous overloads for meaning of Any

def tmap(function: Callable[..., _T], *sequences, **tqdm_kwargs) -> Generator[_T]: ...
