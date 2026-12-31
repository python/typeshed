from datetime import time
from re import Pattern
from typing import Final

PERCENT_REGEX: Final[Pattern[str]]
TIME_REGEX: Final[Pattern[str]]
NUMBER_REGEX: Final[Pattern[str]]

def cast_numeric(value: str) -> float | int | None: ...
def cast_percentage(value: str) -> float | None: ...
def cast_time(value: str) -> time | None: ...
