from __future__ import annotations

import shlex
from io import StringIO
from typing import Optional
from typing_extensions import assert_type

stream = StringIO()


def test_constructor(posix: bool) -> None:
    assert_type(shlex.shlex(stream).get_token(), str)
    assert_type(shlex.shlex(stream).read_token(), str)
    assert_type(shlex.shlex(stream, None, False).get_token(), str)
    assert_type(shlex.shlex(stream, posix=False).get_token(), str)

    assert_type(shlex.shlex(stream, None, True).get_token(), Optional[str])
    assert_type(shlex.shlex(stream, posix=True).get_token(), Optional[str])
    assert_type(shlex.shlex(stream, posix=True).read_token(), Optional[str])
    assert_type(shlex.shlex(stream, posix=posix).get_token(), Optional[str])

    # infile mirrors the type of the infile argument.
    # When infile is omitted, it falls back to the type argument's default, str | None.
    # pyright instead narrows it to None (the runtime default value).
    assert_type(shlex.shlex(stream).infile, Optional[str])  # pyright: ignore[reportAssertTypeFailure]
    assert_type(shlex.shlex(stream, "spam").infile, str)
    assert_type(shlex.shlex(stream, None).infile, None)


# The end of file token is never yielded when iterating
for token in shlex.shlex(stream, posix=True):
    assert_type(token, str)


# An annotation without a type argument accepts both modes
def accepts_any_mode(lexer: shlex.shlex) -> None:
    assert_type(lexer.get_token(), Optional[str])


accepts_any_mode(shlex.shlex(stream))
accepts_any_mode(shlex.shlex(stream, posix=True))


# A subclass without a type argument can be created in both modes
class Subclass(shlex.shlex):
    pass


assert_type(Subclass(stream).get_token(), Optional[str])
assert_type(Subclass(stream, posix=True).get_token(), Optional[str])


class SubclassWithInit(shlex.shlex):
    def __init__(self, text: str) -> None:
        super().__init__(text, posix=True)


assert_type(SubclassWithInit("").get_token(), Optional[str])
