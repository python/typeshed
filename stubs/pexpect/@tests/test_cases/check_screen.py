from __future__ import annotations

from typing_extensions import assert_type

from pexpect.screen import screen

# `encoding=None` limits the screen to `str` input.
unicode_screen = screen(encoding=None)
assert_type(unicode_screen.encoding, "str | None")

# Otherwise `bytes` are decoded, and the contents are always returned as `str`.
s = screen(2, 3)
s.put(b"a")
s.put_abs(1, 2, "b")
assert_type(s.get_abs(1, 1), str)
assert_type(s.get_region(1, 1, 2, 3), "list[str]")
