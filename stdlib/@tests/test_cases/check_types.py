from __future__ import annotations

import sys
import types
from collections import UserDict
from typing import Any, Literal, TypeVar
from typing_extensions import Never, assert_type

_T = TypeVar("_T")

# test `types.SimpleNamespace`

# Valid:
types.SimpleNamespace()
types.SimpleNamespace(x=1, y=2)

if sys.version_info >= (3, 13):
    types.SimpleNamespace(())
    types.SimpleNamespace([])
    types.SimpleNamespace([("x", "y"), ("z", 1)])
    types.SimpleNamespace({})
    types.SimpleNamespace(UserDict({"x": 1, "y": 2}))


# Invalid:
types.SimpleNamespace(1)  # type: ignore
types.SimpleNamespace([1])  # type: ignore
types.SimpleNamespace([["x"]])  # type: ignore
types.SimpleNamespace(**{1: 2})  # type: ignore
types.SimpleNamespace({1: 2})  # type: ignore
types.SimpleNamespace([[1, 2]])  # type: ignore
types.SimpleNamespace(UserDict({1: 2}))  # type: ignore
types.SimpleNamespace([[[], 2]])  # type: ignore

# test: `types.MappingProxyType`
mp = types.MappingProxyType({1: 2, 3: 4})
mp.get("x")  # type: ignore
item = mp.get(1)
assert_type(item, int | None)
item_2 = mp.get(2, 0)
assert_type(item_2, int)
item_3 = mp.get(3, "default")
assert_type(item_3, int | str)
# Default isn't accepted as a keyword argument.
mp.get(4, default="default")  # type: ignore


# test: `types.DynamicClassAttribute`
class DCAtest:
    _value: int | None = None

    @types.DynamicClassAttribute
    def foo(self) -> int | None:
        return self._value

    @foo.setter
    def foo(self, value: int) -> None:
        self._value = value

    @foo.deleter
    def foo(self) -> None:
        self._value = None


# test: `types.FrameType.f_locals` (see #14584)
frame_locals = sys._getframe().f_locals
assert_type(dict(frame_locals), dict[str, Any])
assert_type(frame_locals.copy(), dict[str, Any])  # PEP 667: the proxy's copy() is a dict
frame_locals["key"] = 1
if sys.version_info >= (3, 15):
    assert_type(frame_locals, types.FrameLocalsProxyType | dict[str, Any])
elif sys.version_info < (3, 13):
    assert_type(frame_locals, dict[str, Any])
if sys.version_info >= (3, 13):
    # the proxy's update() takes no keyword arguments; in a function this raises TypeError
    frame_locals.update(x=1)  # type: ignore


# check that NotImplemented is treated as an "Any"
x: int = NotImplemented

# test NotImplementedType usage
assert_type(NotImplemented, types.NotImplementedType)
assert_type(types.NotImplementedType(), types.NotImplementedType)
# test EllipsisType usage
assert_type(Ellipsis, types.EllipsisType)
assert_type(types.EllipsisType(), types.EllipsisType)
# test NoneType usage (disabled, passes with pyright, but mypy errors
# assert_type(None, types.NoneType)
# assert_type(types.NoneType(), types.NoneType)

if sys.version_info >= (3, 11):
    union_type = int | list[_T]

    # pyright and mypy infer different types here
    # ideally this would be `_SpecialForm` (Union)
    assert_type(union_type | Literal[1], types.UnionType | Any)  # pyright: ignore[reportAssertTypeFailure]
    # assert_type(union_type | Literal[1], types.UnionType | type[Literal[1]])  # this is what pyright infers
    # Both mypy and pyright special-case this operation,
    # but in different ways, so we just check that no error is emitted:
    _ = union_type[int]


# test: the PEP 667 proxy (public as `types.FrameLocalsProxyType` from 3.15)
if sys.version_info >= (3, 13):
    # The proxy cannot be resized: these two methods are not defined on it at runtime,
    # so calling them raises AttributeError.
    def check_proxy_clear() -> None:
        proxy = sys._getframe().f_locals
        if not isinstance(proxy, dict):
            assert_type(proxy.clear(), Never)

    def check_proxy_popitem() -> None:
        proxy = sys._getframe().f_locals
        if not isinstance(proxy, dict):
            assert_type(proxy.popitem(), Never)
