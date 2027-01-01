import re
from collections.abc import Generator, Iterable, Sequence
from datetime import datetime, tzinfo
from typing import Final, TypeVar

from dateutil import rrule

MAX_RULES: Final = 1000
MAX_MISSES: Final = 40
WEEKDAYS: Final[tuple[str, ...]]
MONTH_DAYS: Final[tuple[int, ...]]
SAME_KIND: Final[list[int]]
RULE_PARTS: Final[frozenset[str]]
NUMBER_RE: Final[re.Pattern[str]]
ZERO_RE: Final[re.Pattern[str]]
BYDAY_RE: Final[re.Pattern[str]]
POSITIVE_RE: Final[re.Pattern[str]]
UNTIL_RE: Final[re.Pattern[str]]
DAY: Final = 86400
DTSTART_RE: Final[re.Pattern[str]]

def to_seconds(dt: datetime) -> int: ...
def from_seconds(seconds: int) -> datetime: ...

class YearlyRule:
    text: str
    start: datetime
    interval: int
    count: int | None
    month: int | None
    time: int
    weekday: int | None
    nth: int
    days: list[int]
    until: int | None
    def __init__(self, text: str, start: datetime) -> None: ...
    def onset(self, year: int) -> int | None: ...
    def before(self, seconds: int) -> int | None: ...
    def onsets(self) -> Generator[int]: ...

class Onsets(rrule.rrulebase):
    rules: Iterable[YearlyRule]
    dates: list[int]
    def __init__(self, rules: Iterable[YearlyRule], dates: Iterable[int]) -> None: ...
    def before(self, dt: datetime, inc: bool = False) -> datetime | None: ...

_TzInfoT = TypeVar("_TzInfoT", bound=tzinfo)

def readRules(text: str) -> list[list[str]]: ...
def replaceRules(tzinfo: _TzInfoT, observances: Sequence[Sequence[str]]) -> _TzInfoT: ...
