from _typeshed import IdentityFunction
from collections.abc import Callable, Sequence
from logging import Logger
from typing import Any, Protocol, TypeVar, type_check_only

_R = TypeVar("_R")

logging_logger: Logger

@type_check_only
class _SupportsWarning(Protocol):
    def warning(self, msg: str, error: Exception, delay: float | int, /) -> object: ...

def retry_call(
    f: Callable[..., _R],
    fargs: Sequence[Any] | None = None,
    fkwargs: dict[str, Any] | None = None,
    exceptions: type[Exception] | tuple[type[Exception], ...] = ...,
    tries: int = -1,
    delay: float | int = 0,
    max_delay: float | int | None = None,
    backoff: float | int = 1,
    jitter: tuple[float | int, float | int] | float | int = 0,
    logger: _SupportsWarning | None = ...,
) -> _R: ...
def retry(
    exceptions: type[Exception] | tuple[type[Exception], ...] = ...,
    tries: int = -1,
    delay: float | int = 0,
    max_delay: float | int | None = None,
    backoff: float | int = 1,
    jitter: tuple[float | int, float | int] | float | int = 0,
    logger: _SupportsWarning | None = ...,
) -> IdentityFunction: ...
