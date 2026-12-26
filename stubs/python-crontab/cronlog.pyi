from _typeshed import StrOrBytesPath
from codecs import StreamReaderWriter
from collections.abc import Generator, Iterator
from datetime import datetime
from types import TracebackType
from typing import Any
from typing_extensions import Self

MATCHER: str

class LogReader:
    filename: StrOrBytesPath
    mass: int
    size: int
    read: int
    pipe: StreamReaderWriter | None
    def __init__(self, filename: StrOrBytesPath, mass: int = 4096) -> None: ...
    def __enter__(self) -> Self: ...
    def __exit__(
        self, error_type: type[BaseException] | None, value: BaseException | None, traceback: TracebackType | None
    ) -> None: ...
    def __iter__(self) -> Iterator[str]: ...
    def readlines(self, until: int = 0) -> Generator[tuple[int, str]]: ...

def cron_date_to_datetime(cron_str: str) -> datetime: ...

class CronLog(LogReader):
    user: str | None
    def __init__(self, filename: StrOrBytesPath = "/var/log/syslog", user: str | None = None) -> None: ...
    def for_program(self, command: str) -> ProgramLog: ...
    # Values are strings, except for "date", which is a datetime.
    def __iter__(self) -> Generator[dict[str, Any]]: ...  # type: ignore[override]

class ProgramLog:
    log: CronLog
    command: str
    def __init__(self, log: CronLog, command: str) -> None: ...
    def __iter__(self) -> Generator[dict[str, Any]]: ...
