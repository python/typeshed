from collections.abc import Callable, MutableMapping
from typing import Literal, TypeAlias

from bleach import _HTMLAttrKey

_HTMLAttrs: TypeAlias = MutableMapping[_HTMLAttrKey | Literal["_text"], str]
_Callback: TypeAlias = Callable[[_HTMLAttrs, bool], _HTMLAttrs | None]  # noqa: Y047

def nofollow(attrs: _HTMLAttrs, new: bool = False) -> _HTMLAttrs: ...
def target_blank(attrs: _HTMLAttrs, new: bool = False) -> _HTMLAttrs: ...
