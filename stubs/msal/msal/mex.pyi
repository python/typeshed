from logging import Logger
from typing import Any, TypedDict, type_check_only
from xml.etree.ElementTree import Element

from .oauth2cli.http import _HttpClientLike

logger: Logger

@type_check_only
class _WsTrustEndpoint(TypedDict):
    address: str
    action: str | None

def send_request(mex_endpoint: str, http_client: _HttpClientLike, **kwargs: Any) -> _WsTrustEndpoint | None: ...

class Mex:
    NS: dict[str, str]
    ACTION_13: str
    ACTION_2005: str
    dom: Element
    def __init__(self, mex_document: str) -> None: ...
    def get_wstrust_username_password_endpoint(self) -> _WsTrustEndpoint | None: ...
