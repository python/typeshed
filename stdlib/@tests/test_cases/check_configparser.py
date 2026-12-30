from configparser import ConfigParser, RawConfigParser, SectionProxy
from typing_extensions import assert_type

sp = SectionProxy(RawConfigParser(), "")
assert_type(sp.get("foo", fallback="hi"), str)

cp = ConfigParser(allow_no_value=True)
cp["section"] = {"key": None}
cp["section"] = {"key": "value", "other": None}
