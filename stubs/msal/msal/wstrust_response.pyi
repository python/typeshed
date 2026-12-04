from typing import TypedDict, type_check_only

SAML_TOKEN_TYPE_V1: str
SAML_TOKEN_TYPE_V2: str
WSS_SAML_TOKEN_PROFILE_V1_1: str
WSS_SAML_TOKEN_PROFILE_V2: str

@type_check_only
class _SamlToken(TypedDict):
    token: bytes
    type: str

def parse_response(body: str) -> _SamlToken: ...
def parse_error(body: str) -> dict[str, str | None] | None: ...
def findall_content(xml_string: str, tag: str) -> list[str]: ...
def parse_token_by_re(raw_response: str) -> _SamlToken | None: ...
