from io import BytesIO, StringIO
from typing_extensions import assert_type

import yaml


class PlainTextWriter:
    def write(self, data: str) -> int:
        return len(data)


class TextWriterWithEncoding:
    encoding: str | None = None

    def write(self, data: str) -> int:
        return len(data)


data = {"answer": 42}
node = yaml.ScalarNode("tag:yaml.org,2002:int", "42")
maybe_encoding: str | None = None

# stream=None preserves str/bytes return types
assert_type(yaml.dump(data), str)
assert_type(yaml.dump(data, encoding="utf-8"), bytes)
assert_type(yaml.safe_dump(data), str)
assert_type(yaml.safe_dump(data, encoding="utf-8"), bytes)
assert_type(yaml.dump_all([data]), str)
assert_type(yaml.dump_all([data], encoding="utf-8"), bytes)
assert_type(yaml.safe_dump_all([data]), str)
assert_type(yaml.safe_dump_all([data], encoding="utf-8"), bytes)
assert_type(yaml.serialize(node), str)
assert_type(yaml.serialize(node, encoding="utf-8"), bytes)
assert_type(yaml.serialize_all([node]), str)
assert_type(yaml.serialize_all([node], encoding="utf-8"), bytes)

# Binary streams require an explicit encoding
yaml.dump(data, BytesIO())  # type: ignore
yaml.dump_all([data], BytesIO())  # type: ignore
yaml.safe_dump(data, BytesIO())  # type: ignore
yaml.safe_dump_all([data], BytesIO())  # type: ignore
yaml.serialize(node, BytesIO())  # type: ignore
yaml.serialize_all([node], BytesIO())  # type: ignore

assert_type(yaml.dump(data, BytesIO(), encoding="utf-8"), None)
assert_type(yaml.dump_all([data], BytesIO(), encoding="utf-8"), None)
assert_type(yaml.safe_dump(data, BytesIO(), encoding="utf-8"), None)
assert_type(yaml.safe_dump_all([data], BytesIO(), encoding="utf-8"), None)
assert_type(yaml.serialize(node, BytesIO(), encoding="utf-8"), None)
assert_type(yaml.serialize_all([node], BytesIO(), encoding="utf-8"), None)

# Text streams with an encoding attribute accept both omitted/None and str encodings
assert_type(yaml.dump(data, StringIO()), None)
assert_type(yaml.dump(data, StringIO(), encoding="utf-8"), None)
assert_type(yaml.dump(data, StringIO(), encoding=maybe_encoding), None)
assert_type(yaml.safe_dump(data, StringIO()), None)
assert_type(yaml.safe_dump(data, StringIO(), encoding="utf-8"), None)
assert_type(yaml.safe_dump(data, StringIO(), encoding=maybe_encoding), None)
assert_type(yaml.dump_all([data], StringIO(), encoding="utf-8"), None)
assert_type(yaml.safe_dump_all([data], StringIO(), encoding="utf-8"), None)
assert_type(yaml.serialize(node, StringIO(), encoding="utf-8"), None)
assert_type(yaml.serialize_all([node], StringIO(), encoding="utf-8"), None)

assert_type(yaml.safe_dump(data, TextWriterWithEncoding()), None)
assert_type(yaml.safe_dump(data, TextWriterWithEncoding(), encoding="utf-8"), None)
assert_type(yaml.safe_dump(data, TextWriterWithEncoding(), encoding=maybe_encoding), None)

# Custom text writers without an encoding attribute reject explicit encodings
assert_type(yaml.dump(data, PlainTextWriter()), None)
assert_type(yaml.dump_all([data], PlainTextWriter()), None)
assert_type(yaml.safe_dump(data, PlainTextWriter()), None)
assert_type(yaml.safe_dump_all([data], PlainTextWriter()), None)
assert_type(yaml.serialize(node, PlainTextWriter()), None)
assert_type(yaml.serialize_all([node], PlainTextWriter()), None)

yaml.dump(data, PlainTextWriter(), encoding="utf-8")  # type: ignore
yaml.dump_all([data], PlainTextWriter(), encoding="utf-8")  # type: ignore
yaml.safe_dump(data, PlainTextWriter(), encoding="utf-8")  # type: ignore
yaml.safe_dump_all([data], PlainTextWriter(), encoding="utf-8")  # type: ignore
yaml.serialize(node, PlainTextWriter(), encoding="utf-8")  # type: ignore
yaml.serialize_all([node], PlainTextWriter(), encoding="utf-8")  # type: ignore
