from logging import Logger
from typing import Final

from oauthlib.common import Request
from oauthlib.oauth2.rfc6749.grant_types.base import GrantTypeBase
from oauthlib.oauth2.rfc6749.tokens import TokenBase

log: Logger

class DeviceCodeGrant(GrantTypeBase):
    DEVICE_CODE_AUTHORIZED: Final = "authorized"
    DEVICE_CODE_PENDING: Final = "authorization_pending"
    DEVICE_CODE_SLOW_DOWN: Final = "slow_down"
    DEVICE_CODE_EXPIRED: Final = "expired_token"
    DEVICE_CODE_DENIED: Final = "access_denied"
    def validate_device_authorization_request(self, request: Request) -> None: ...
    def validate_device_code(self, request: Request) -> None: ...
    def create_authorization_response(self, request: Request, token_handler: TokenBase) -> tuple[dict[str, str], str, int]: ...
    def validate_token_request(self, request: Request) -> None: ...
    def create_token_response(self, request: Request, token_handler: TokenBase) -> tuple[dict[str, str], str, int]: ...
