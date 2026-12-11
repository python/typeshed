from datetime import date, datetime, time, timedelta

Date: type[date]
Time: type[time]
TimeDelta: type[timedelta]
Timestamp: type[datetime]

def DateFromTicks(ticks: float | int | None) -> date: ...
def TimeFromTicks(ticks: float | int | None) -> time: ...
def TimestampFromTicks(ticks: float | int | None) -> datetime: ...
