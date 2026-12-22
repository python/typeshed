from __future__ import annotations

from typing_extensions import assert_type

from vobject.base import checkName

assert_type(checkName("X-FOO", "name"), str)
