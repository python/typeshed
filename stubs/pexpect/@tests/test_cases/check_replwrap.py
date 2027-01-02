from __future__ import annotations

from collections.abc import Awaitable
from typing_extensions import assert_type

import pexpect
from pexpect.replwrap import REPLWrapper, bash, python


def check_constructor(child: pexpect.spawn[str], bytes_child: pexpect.spawn[bytes]) -> None:
    REPLWrapper("python", ">>> ", None)
    REPLWrapper(child, ">>> ", "import sys; sys.ps1={0!r}; sys.ps2={1!r}", extra_init_cmd="x = 1")
    # The output is joined as `str`, so a `bytes` child doesn't work.
    REPLWrapper(bytes_child, ">>> ", None)  # type: ignore


def check_run_command(repl: REPLWrapper, async_: bool) -> None:
    assert_type(repl.child, "pexpect.spawn[str]")
    assert_type(repl.run_command("1 + 1"), str)
    assert_type(repl.run_command("1 + 1", timeout=None), str)
    assert_type(repl.run_command("1 + 1", async_=True), Awaitable[str])
    assert_type(repl.run_command("1 + 1", None, True), Awaitable[str])
    assert_type(repl.run_command("1 + 1", async_=async_), "str | Awaitable[str]")


def check_factories() -> None:
    assert_type(python(), REPLWrapper)
    assert_type(bash(), REPLWrapper)
