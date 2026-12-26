from collections.abc import Iterable
from typing import Literal, overload

from . import patch as patch
from .exceptions import HunkApplyException as HunkApplyException, SubprocessException as SubprocessException
from .snippets import remove as remove, which as which

def apply_patch(diffs: patch.diffobj | Iterable[patch.diffobj]) -> None: ...

@overload
def apply_diff(
    diff: patch.diffobj, text: str | Iterable[str], reverse: bool = False, use_patch: Literal[False] = False
) -> list[str]: ...
@overload
def apply_diff(
    diff: patch.diffobj, text: str | Iterable[str], reverse: bool, use_patch: Literal[True]
) -> tuple[list[str], list[str] | None]: ...
@overload
def apply_diff(
    diff: patch.diffobj, text: str | Iterable[str], reverse: bool = False, *, use_patch: Literal[True]
) -> tuple[list[str], list[str] | None]: ...
@overload
def apply_diff(
    diff: patch.diffobj, text: str | Iterable[str], reverse: bool = False, use_patch: bool = False
) -> list[str] | tuple[list[str], list[str] | None]: ...
