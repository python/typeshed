from __future__ import annotations

from collections import UserDict
from collections.abc import MutableMapping
from typing import Any
from typing_extensions import assert_type


def check_locals_is_a_mutable_mapping() -> None:
    # `locals()` is not necessarily a `dict`: at class scope it returns whatever the
    # metaclass's `__prepare__` returned. It still supports the `MutableMapping` API.
    # See #14584.
    assert_type(locals(), MutableMapping[str, Any])
    assert_type(dict(locals()), dict[str, Any])


def check_mutating_the_returned_mapping() -> None:
    namespace = locals()
    namespace["key"] = 1
    namespace.setdefault("other", 2)
    namespace.update({"third": 3})
    namespace.pop("key")
    assert "other" in namespace


def check_unpacking_locals() -> None:
    def func(**kwargs: Any) -> None: ...

    func(**locals())


class CustomPrepMeta(type):
    @classmethod
    def __prepare__(cls, name: str, bases: tuple[type, ...], /, **kwds: Any) -> UserDict[str, Any]:
        return UserDict()


class WithCustomNamespace(metaclass=CustomPrepMeta):
    # In this class body, `locals()` is the `UserDict` returned by `__prepare__`.
    namespace = locals()
