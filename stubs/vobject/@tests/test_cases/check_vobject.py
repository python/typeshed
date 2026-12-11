from __future__ import annotations

import re
from typing_extensions import assert_type

import vobject.base
import vobject.icalendar
import vobject.vcard

start_year: int = vobject.icalendar.VTIMEZONE_START_YEAR
end_year: int = vobject.icalendar.VTIMEZONE_END_YEAR
min_start_year: int = vobject.icalendar.VTIMEZONE_MIN_START_YEAR
max_end_year: int = vobject.icalendar.VTIMEZONE_MAX_END_YEAR
utc_until_re: re.Pattern[str] = vobject.icalendar.UTC_UNTIL_RE
offset_re: re.Pattern[str] = vobject.icalendar.OFFSET_RE

nickname: vobject.vcard.Nickname


def check_new_helpers(line: vobject.base.ContentLine, component: vobject.base.Component) -> None:
    assert_type(vobject.base.isTextValue(line), bool)
    assert_type(vobject.vcard.isBase64Encoding("base64"), bool)
    assert_type(vobject.vcard.splitComponents("a;b"), list[str])
    assert_type(vobject.icalendar.datetimeYears(component), list[int])
    assert_type(vobject.icalendar.vtimezoneYears([2026]), tuple[int, int])
    assert_type(vobject.icalendar.localUntil("FREQ=YEARLY", "+0100"), str)
    with vobject.icalendar.VCalendar2_0.transformContext(component):
        pass
