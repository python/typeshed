from collections.abc import Callable
from typing import Generic, Literal, ParamSpec, TypeVar, overload

_P = ParamSpec("_P")
_T = TypeVar("_T")
_RaiseOnLimit = TypeVar("_RaiseOnLimit", Literal[True], bool, default=Literal[True])

class RateLimitDecorator(Generic[_RaiseOnLimit]):
    def __init__(
        self, calls: int = 15, period: float | int = 900, clock: Callable[[], float] = ..., raise_on_limit: _RaiseOnLimit = True
    ) -> None: ...

    @overload
    def __call__(self: RateLimitDecorator[Literal[True]], func: Callable[_P, _T]) -> Callable[_P, _T]: ...
    @overload
    def __call__(self, func: Callable[_P, _T]) -> Callable[_P, _T | None]: ...

def sleep_and_retry(func: Callable[_P, _T]) -> Callable[_P, _T]: ...
