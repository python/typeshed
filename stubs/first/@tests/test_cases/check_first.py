from typing import TypeGuard
from typing_extensions import TypeIs, assert_type

from first import first


def is_text(value: int | str) -> TypeGuard[str]:
    return isinstance(value, str)


def is_number(value: int | str) -> TypeIs[int]:
    return isinstance(value, int)


def check(values: list[int | str], fallback: bytes) -> None:
    assert_type(first(values, key=is_text), str | None)
    assert_type(first(values, key=is_number), int | None)
    assert_type(first(values, fallback, is_text), str | bytes)
    assert_type(first(values, default=fallback, key=is_number), int | bytes)
    assert_type(first(values, key=bool), int | str | None)
