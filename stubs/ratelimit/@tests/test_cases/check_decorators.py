from typing_extensions import assert_type

from ratelimit import limits, rate_limited


def fetch(key: int) -> str:
    return str(key)


def test_limits(raise_on_limit: bool) -> None:
    assert_type(limits()(fetch)(1), str)
    assert_type(limits(raise_on_limit=True)(fetch)(1), str)
    assert_type(limits(raise_on_limit=False)(fetch)(1), str | None)
    assert_type(rate_limited(raise_on_limit=raise_on_limit)(fetch)(1), str | None)
