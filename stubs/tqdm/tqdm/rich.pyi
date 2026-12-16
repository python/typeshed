from _typeshed import FloatInt, Incomplete, SupportsWrite
from abc import ABC, abstractmethod
from collections.abc import Iterable, Mapping
from typing import TypeVar, overload, type_check_only
from typing_extensions import Never

from .std import tqdm as std_tqdm

__all__ = ["tqdm_rich", "trrange", "tqdm", "trange"]

_T = TypeVar("_T")

# Actually rich.progress.ProgressColumn
@type_check_only
class _ProgressColumn(ABC):
    max_refresh: FloatInt | None
    def __init__(self, table_column: Incomplete | None = ...) -> None: ...
    def get_table_column(self): ...
    def __call__(self, task): ...
    @abstractmethod
    def render(self, task): ...

class FractionColumn(_ProgressColumn):
    unit_scale: bool
    unit_divisor: int

    def __init__(self, unit_scale: bool = ..., unit_divisor: int = ...) -> None: ...
    def render(self, task): ...

class RateColumn(_ProgressColumn):
    unit: str
    unit_scale: bool
    unit_divisor: int

    def __init__(self, unit: str = ..., unit_scale: bool = ..., unit_divisor: int = ...) -> None: ...
    def render(self, task): ...

class tqdm_rich(std_tqdm[_T]):
    def close(self) -> None: ...
    def clear(self, *_, **__) -> None: ...
    def display(self, *_, **__) -> None: ...
    def reset(self, total: Incomplete | None = ...) -> None: ...

    @overload
    def __init__(
        self,
        iterable: Iterable[_T],
        desc: str | None = ...,
        total: FloatInt | None = ...,
        leave: bool | None = ...,
        file: SupportsWrite[str] | None = ...,
        ncols: int | None = ...,
        mininterval: FloatInt = ...,
        maxinterval: FloatInt = ...,
        miniters: FloatInt | None = ...,
        ascii: bool | str | None = ...,
        disable: bool | None = ...,
        unit: str = ...,
        unit_scale: bool | FloatInt = ...,
        dynamic_ncols: bool = ...,
        smoothing: FloatInt = ...,
        bar_format: str | None = ...,
        initial: FloatInt = ...,
        position: int | None = ...,
        postfix: Mapping[str, object] | str | None = ...,
        unit_divisor: FloatInt = ...,
        write_bytes: bool | None = ...,
        lock_args: tuple[bool | None, FloatInt | None] | tuple[bool | None] | None = ...,
        nrows: int | None = ...,
        colour: str | None = ...,
        delay: FloatInt | None = ...,
        gui: bool = ...,
        *,
        progress: tuple[Incomplete, ...] | None = None,
        options: Mapping[str, Incomplete] | None = None,
        **kwargs,
    ) -> None: ...
    @overload
    def __init__(
        self: tqdm_rich[Never],
        iterable: None = None,
        desc: str | None = ...,
        total: FloatInt | None = ...,
        leave: bool | None = ...,
        file: SupportsWrite[str] | None = ...,
        ncols: int | None = ...,
        mininterval: FloatInt = ...,
        maxinterval: FloatInt = ...,
        miniters: FloatInt | None = ...,
        ascii: bool | str | None = ...,
        disable: bool | None = ...,
        unit: str = ...,
        unit_scale: bool | FloatInt = ...,
        dynamic_ncols: bool = ...,
        smoothing: FloatInt = ...,
        bar_format: str | None = ...,
        initial: FloatInt = ...,
        position: int | None = ...,
        postfix: Mapping[str, object] | str | None = ...,
        unit_divisor: FloatInt = ...,
        write_bytes: bool | None = ...,
        lock_args: tuple[bool | None, FloatInt | None] | tuple[bool | None] | None = ...,
        nrows: int | None = ...,
        colour: str | None = ...,
        delay: FloatInt | None = ...,
        gui: bool = ...,
        *,
        progress: tuple[Incomplete, ...] | None = None,
        options: Mapping[str, Incomplete] | None = None,
        **kwargs,
    ) -> None: ...

def trrange(*args, **kwargs) -> tqdm_rich[int]: ...

tqdm = tqdm_rich
trange = trrange
