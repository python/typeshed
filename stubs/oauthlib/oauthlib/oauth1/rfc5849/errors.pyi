from oauthlib.common import Request

class OAuth1Error(Exception):
    error: str | None
    description: str
    uri: str | None
    status_code: int
    def __init__(
        self,
        description: str | None = None,
        uri: str | None = None,
        status_code: int = 400,
        request: Request | None = None,
    ) -> None: ...
    def in_uri(self, uri: str) -> str: ...
    @property
    def twotuples(self) -> list[tuple[str, str | None]]: ...
    @property
    def urlencoded(self) -> str: ...

class InsecureTransportError(OAuth1Error):
    error: str
    description: str

class InvalidSignatureMethodError(OAuth1Error):
    error: str

class InvalidRequestError(OAuth1Error):
    error: str

class InvalidClientError(OAuth1Error):
    error: str
