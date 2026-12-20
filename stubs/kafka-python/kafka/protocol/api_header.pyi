from .api_data import JsonSchemaData
from .data_container import DataContainer

class ApiHeader(DataContainer, metaclass=JsonSchemaData):
    __slots__ = ()
    def __init_subclass__(cls, **kw) -> None: ...
    def encode(self, flexible: bool = False): ...
    def encode_into(self, out, flexible: bool = False) -> None: ...
    @classmethod
    def decode(cls, data, flexible: bool = False): ...  # type: ignore[override]

class ResponseClassRegistry:
    @classmethod
    def register_response_class(cls, response_class) -> None: ...
    @classmethod
    def get_response_class(cls, request_header): ...

class RequestHeader(ApiHeader):
    # The attributes are created at runtime by the metaclass, from
    # kafka/protocol/schemas/resources/RequestHeader.json.
    request_api_key: int
    request_api_version: int
    correlation_id: int
    client_id: str | None
    def get_response_class(self): ...

class ResponseHeader(ApiHeader):
    # The attributes are created at runtime by the metaclass, from
    # kafka/protocol/schemas/resources/ResponseHeader.json.
    correlation_id: int
