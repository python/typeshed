from __future__ import annotations

from typing_extensions import assert_type

from docker.models.containers import Container
from docker.types.daemon import CancellableStream


def check_exec_run(c: Container, flag: bool) -> None:
    assert_type(c.exec_run("ls").output, bytes)
    assert_type(c.exec_run("ls", detach=True).output, str)
    assert_type(c.exec_run("ls", stream=True).output, CancellableStream[bytes])
    assert_type(c.exec_run("ls", demux=True).output, tuple[bytes | None, bytes | None])
    _, output = c.exec_run("ls")
    assert_type(output, bytes)
    # Non-literal flags must be accepted as well.
    c.exec_run("ls", detach=flag, stream=flag, socket=flag, demux=flag)
