import datetime
from _typeshed import Incomplete
from collections.abc import Callable
from math import _SupportsFloatOrIndex
from typing import Any, Final, TypeAlias

_SkyfieldTime: TypeAlias = Incomplete  # skyfield.timelib.Time
_SkyfieldTimescale: TypeAlias = Incomplete  # skyfield.timelib.Timescale
_SkyfieldBody: TypeAlias = Incomplete  # skyfield.vectorlib.VectorFunction

hour: Final[float]
minute: Final[float]
second: Final[float]
newton_precision: Final[float]

def calculate_equinoxes(year: int, timezone: str = "UTC") -> tuple[datetime.date, datetime.date]: ...
def get_current_longitude(current_date: _SkyfieldTime, earth: _SkyfieldBody, sun: _SkyfieldBody) -> float: ...
def newton(f: Callable[..., float], x0: float, x1: float, precision: float = ..., **func_kwargs: Any) -> float: ...
def newton_angle_function(
    t: float, ts: _SkyfieldTimescale, target_angle: float, body1: _SkyfieldBody, body2: _SkyfieldBody
) -> float: ...
def solar_term(year: int, degrees: _SupportsFloatOrIndex, timezone: str = "UTC") -> datetime.date: ...
