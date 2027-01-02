import sys
from collections.abc import Awaitable, Iterable
from typing import Literal, overload

from .pty_spawn import spawn

PY3: bool
basestring = str
PEXPECT_PROMPT: str
PEXPECT_CONTINUATION_PROMPT: str

class REPLWrapper:
    child: spawn[str]
    prompt: str
    continuation_prompt: str
    def __init__(
        self,
        cmd_or_spawn: str | spawn[str],
        orig_prompt: str,
        prompt_change: str | None,
        new_prompt: str = "[PEXPECT_PROMPT>",
        continuation_prompt: str = "[PEXPECT_PROMPT+",
        extra_init_cmd: str | None = None,
    ) -> None: ...
    def set_prompt(self, orig_prompt: str, prompt_change: str) -> None: ...

    @overload
    def run_command(self, command: str, timeout: float | int | None = -1, async_: Literal[False] = False) -> str: ...
    @overload
    def run_command(self, command: str, timeout: float | int | None, async_: Literal[True]) -> Awaitable[str]: ...
    @overload
    def run_command(self, command: str, timeout: float | int | None = -1, *, async_: Literal[True]) -> Awaitable[str]: ...
    @overload
    def run_command(self, command: str, timeout: float | int | None = -1, async_: bool = False) -> str | Awaitable[str]: ...

def python(command: str = sys.executable) -> REPLWrapper: ...
def bash(command: str = "bash") -> REPLWrapper: ...
def zsh(command: str = "zsh", args: Iterable[str] = ("--no-rcs", "-V", "+Z")) -> REPLWrapper: ...
