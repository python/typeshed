from datetime import datetime
from logging import Logger
from typing import Any

from .oauth2cli.http import _HttpClientLike
from .wstrust_response import _SamlToken

logger: Logger

def send_request(
    username: str,
    password: str,
    cloud_audience_urn: str,
    endpoint_address: str,
    soap_action: str | None,
    http_client: _HttpClientLike,
    **kwargs: Any,
) -> _SamlToken: ...
def escape_xml(s: str) -> str: ...
def wsu_time_format(datetime_obj: datetime) -> str: ...
