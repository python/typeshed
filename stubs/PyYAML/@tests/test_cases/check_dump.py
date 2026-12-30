# In CI, pyright resolves the installed types-PyYAML release (a dependency of another
# package's requirements) instead of these stubs, so it would flag the ignores below.
# mypy checks them against these stubs.
# pyright: reportUnnecessaryTypeIgnoreComment=false
from __future__ import annotations

import sys
from io import BytesIO, StringIO
from typing_extensions import assert_type

import yaml


class TextWriter:
    def write(self, data: str, /) -> None: ...


class TextWriterWithEncoding(TextWriter):
    encoding: str | None = None


data = {"answer": 42}
node = yaml.ScalarNode("tag:yaml.org,2002:int", "42")
maybe_encoding: str | None = None

# Without an encoding, the dumpers write str.
assert_type(yaml.dump(data, StringIO()), None)
assert_type(yaml.safe_dump(data, TextWriter()), None)
assert_type(yaml.serialize(node, StringIO()), None)
yaml.dump(data, BytesIO())  # type: ignore
yaml.dump_all([data], BytesIO())  # type: ignore
yaml.safe_dump(data, BytesIO())  # type: ignore
yaml.safe_dump_all([data], BytesIO())  # type: ignore
yaml.serialize(node, BytesIO())  # type: ignore
yaml.serialize_all([node], BytesIO())  # type: ignore

# With an encoding, they write bytes, unless the stream has an `encoding` attribute.
assert_type(yaml.dump(data, BytesIO(), encoding="utf-8"), None)
assert_type(yaml.safe_dump_all([data], BytesIO(), encoding="utf-8"), None)
assert_type(yaml.serialize_all([node], BytesIO(), encoding="utf-8"), None)
assert_type(yaml.dump(data, sys.stdout, encoding="utf-8"), None)
assert_type(yaml.safe_dump(data, TextWriterWithEncoding(), encoding=maybe_encoding), None)
yaml.safe_dump(data, TextWriter(), encoding="utf-8")  # type: ignore
yaml.safe_dump(data, BytesIO(), encoding=maybe_encoding)  # type: ignore

# Without a stream, they return the document.
assert_type(yaml.dump(data), str)
assert_type(yaml.dump(data, encoding="utf-8"), bytes)
