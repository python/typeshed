from __future__ import annotations

from datetime import date, datetime, time, timedelta, timezone, tzinfo
from typing import Any, Union, cast
from typing_extensions import assert_type

UTC: timezone = timezone.utc

dt_none = cast(datetime[None], None)
dt_tz = cast(datetime[tzinfo], None)
dt_both = cast(datetime[Union[tzinfo, None]], None)

time_none = cast(time[None], None)
time_tz = cast(time[tzinfo], None)
time_both = cast(time[Union[tzinfo, None]], None)

# Constructors

assert_type(datetime(2000, 1, 1), datetime[None])
assert_type(datetime(2000, 1, 1, tzinfo=None), datetime[None])
assert_type(datetime(2000, 1, 1, tzinfo=UTC), datetime[tzinfo])

assert_type(datetime.fromtimestamp(0), datetime[None])
assert_type(datetime.fromtimestamp(0, None), datetime[None])
assert_type(datetime.fromtimestamp(0, UTC), datetime[tzinfo])
assert_type(datetime.utcfromtimestamp(0), datetime[None])  # pyright: ignore[reportDeprecated]

assert_type(datetime.now(), datetime[None])
assert_type(datetime.now(None), datetime[None])
assert_type(datetime.now(UTC), datetime[tzinfo])
assert_type(datetime.today(), datetime[None])
assert_type(datetime.utcnow(), datetime[None])  # pyright: ignore[reportDeprecated]

assert_type(datetime.fromisoformat("2000-01-01"), Union[datetime[tzinfo], datetime[None]])

assert_type(datetime.strptime("", ""), datetime[Any])

assert_type(time(), time[None])
assert_type(time(tzinfo=None), time[None])
assert_type(time(tzinfo=UTC), time[tzinfo])
assert_type(time(1, 2, 3, 4, UTC), time[tzinfo])


def check_bare_datetime(a: datetime, b: datetime) -> None:
    assert_type(a < b, bool)
    assert_type(a <= b, bool)
    assert_type(a > b, bool)
    assert_type(a >= b, bool)
    assert_type(a - b, timedelta)


# Comparisons

assert_type(dt_none < dt_none, bool)
assert_type(dt_tz < dt_tz, bool)
assert_type(dt_both < dt_both, bool)

assert_type(dt_both < dt_none, bool)
assert_type(dt_both < dt_tz, bool)
assert_type(dt_none < dt_both, bool)

_ = dt_none < dt_tz  # type: ignore
_ = dt_tz < dt_none  # type: ignore

# Sub

assert_type(dt_none - dt_none, timedelta)
assert_type(dt_tz - dt_tz, timedelta)
assert_type(dt_both - dt_both, timedelta)

assert_type(dt_both - dt_none, timedelta)
assert_type(dt_both - dt_tz, timedelta)
assert_type(dt_none - dt_both, timedelta)
assert_type(dt_tz - dt_both, timedelta)

_ = dt_none - dt_tz  # type: ignore
_ = dt_tz - dt_none  # type: ignore

# Combine

d = date(2000, 1, 1)
naive_time = time(12, 0)
aware_time = time(12, 0, tzinfo=UTC)

assert_type(datetime.combine(d, naive_time), datetime[None])
assert_type(datetime.combine(d, aware_time), datetime[tzinfo])
assert_type(datetime.combine(d, time_both), datetime[Union[tzinfo, None]])
assert_type(datetime.combine(d, aware_time, tzinfo=None), datetime[None])
assert_type(datetime.combine(d, naive_time, tzinfo=UTC), datetime[tzinfo])
assert_type(datetime.combine(date.today(), time(1, 1, 1)).tzinfo, None)

# Time constructors, replace and attributes

assert_type(time_none.tzinfo, None)
assert_type(time_tz.tzinfo, tzinfo)
assert_type(time_both.tzinfo, Union[tzinfo, None])

assert_type(time_none.replace(hour=1), time[None])
assert_type(time_none.replace(hour=1, tzinfo=None), time[None])
assert_type(time_none.replace(hour=1, tzinfo=UTC), time[tzinfo])
assert_type(time_none.replace(1, 2, 3, 4, UTC), time[tzinfo])
assert_type(time_none.replace(1, 2, 3, 4, None), time[None])
assert_type(time_tz.replace(hour=1), time[tzinfo])
assert_type(time_tz.replace(hour=1, tzinfo=None), time[None])
assert_type(time_tz.replace(hour=1, tzinfo=UTC), time[tzinfo])
assert_type(time_both.replace(hour=1), time[Union[tzinfo, None]])
assert_type(time_both.replace(hour=1, tzinfo=None), time[None])
assert_type(time_both.replace(hour=1, tzinfo=UTC), time[tzinfo])

assert_type(dt_none.time(), time[None])
assert_type(dt_none.timetz(), time[None])
assert_type(dt_tz.time(), time[None])
assert_type(dt_tz.timetz(), time[tzinfo])
assert_type(dt_both.timetz(), time[Union[tzinfo, None]])

# Replace

assert_type(dt_none.replace(year=2001), datetime[None])
assert_type(dt_none.replace(year=2001, tzinfo=None), datetime[None])
assert_type(dt_none.replace(year=2001, tzinfo=UTC), datetime[tzinfo])
assert_type(dt_tz.replace(year=2001), datetime[tzinfo])
assert_type(dt_tz.replace(year=2001, tzinfo=None), datetime[None])
assert_type(dt_tz.replace(year=2001, tzinfo=UTC), datetime[tzinfo])
assert_type(dt_both.replace(year=2001), datetime[Union[tzinfo, None]])
assert_type(dt_both.replace(year=2001, tzinfo=None), datetime[None])
assert_type(dt_both.replace(year=2001, tzinfo=UTC), datetime[tzinfo])

# Attributes

assert_type(dt_none.tzinfo, None)
assert_type(dt_tz.tzinfo, tzinfo)
assert_type(dt_both.tzinfo, Union[tzinfo, None])
