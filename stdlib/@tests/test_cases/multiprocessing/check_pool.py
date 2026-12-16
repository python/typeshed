from __future__ import annotations

from collections.abc import Iterator
from multiprocessing.pool import IMapIterator, IMapUnorderedIterator, Pool
from typing_extensions import assert_type


def check(pool: Pool, chunksize: int) -> None:
    assert_type(pool.imap(str, [1, 2]), IMapIterator[str])
    assert_type(pool.imap(str, [1, 2], 1), IMapIterator[str])
    assert_type(pool.imap(str, [1, 2], chunksize=1), IMapIterator[str])
    assert_type(pool.imap(str, [1, 2], 2), Iterator[str])
    assert_type(pool.imap(str, [1, 2], chunksize), Iterator[str])
    assert_type(pool.imap_unordered(str, [1, 2]), IMapUnorderedIterator[str])
    assert_type(pool.imap_unordered(str, [1, 2], chunksize=1), IMapUnorderedIterator[str])
    assert_type(pool.imap_unordered(str, [1, 2], 2), Iterator[str])
    assert_type(pool.imap_unordered(str, [1, 2], chunksize), Iterator[str])
    assert_type(pool.imap(str, [1, 2]).next(timeout=1), str)
    assert_type(pool.imap_unordered(str, [1, 2], 1).next(timeout=1), str)
    pool.imap(str, [1, 2], None)  # type: ignore
    pool.imap_unordered(str, [1, 2], None)  # type: ignore
    pool.imap(str, [1, 2], 2).next(timeout=1)  # type: ignore
    pool.imap_unordered(str, [1, 2], 2).next(timeout=1)  # type: ignore
    pool.imap(str, [1, 2], chunksize).next(timeout=1)  # type: ignore
    pool.imap_unordered(str, [1, 2], chunksize).next(timeout=1)  # type: ignore
