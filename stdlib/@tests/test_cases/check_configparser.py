from configparser import ConfigParser, RawConfigParser, SectionProxy
from typing_extensions import assert_type

sp = SectionProxy(RawConfigParser(), "")
assert_type(sp.get("foo", fallback="hi"), str)

raw = RawConfigParser()
raw.set("section", "option", 1.5)
raw.set("section", "option", 1)
raw.set("section", "option", b"bytes")

cp = ConfigParser()
cp.set("section", "option", "value")
cp.set("section", "option", None)
cp.set("section", "option", 1)  # type: ignore[arg-type]
