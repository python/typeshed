from _typeshed import Unused
from _typeshed.wsgi import WSGIApplication
from collections.abc import Callable, Iterable, Mapping
from typing import Any, Literal
from typing_extensions import Unpack

from waitress.adjustments import _AdjustmentsParams
from waitress.server import BaseWSGIServer
from waitress.wasyncore import _SocketMap

def serve(
    app: WSGIApplication,
    *,
    _server: Callable[..., BaseWSGIServer] = ...,
    _quiet: bool = False,
    _profile: bool = False,
    map: _SocketMap | None = None,
    **kw: Unpack[_AdjustmentsParams],
) -> None: ...
def serve_paste(
    app: WSGIApplication, global_conf: Unused, *, map: _SocketMap | None = None, **kw: Unpack[_AdjustmentsParams]
) -> Literal[0]: ...
def profile(cmd: str, globals: dict[str, Any], locals: Mapping[str, Any], sort_order: Iterable[str], callers: bool) -> None: ...
