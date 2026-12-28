from _typeshed import FloatInt
from typing import Any
from typing_extensions import Self

from ..span import Span
from ..tracer import Tracer
from .context import SpanContext
from .tracer import MockTracer

class MockSpan(Span):
    operation_name: str | None
    start_time: float | None
    parent_id: int | None
    tags: dict[str, Any]
    finish_time: FloatInt
    finished: bool
    logs: list[LogData]
    def __init__(
        self,
        tracer: Tracer,
        operation_name: str | None = None,
        context: SpanContext | None = None,
        parent_id: int | None = None,
        tags: dict[str, Any] | None = None,
        start_time: FloatInt | None = None,
    ) -> None: ...
    @property
    def tracer(self) -> MockTracer: ...
    @property
    def context(self) -> SpanContext: ...
    def set_operation_name(self, operation_name: str) -> Self: ...
    def set_tag(self, key: str, value: str | bool | FloatInt) -> Self: ...
    def log_kv(self, key_values: dict[str, Any], timestamp: FloatInt | None = None) -> Self: ...
    def set_baggage_item(self, key: str, value: str) -> Self: ...

class LogData:
    key_values: dict[str, Any]
    timestamp: FloatInt
    def __init__(self, key_values: dict[str, Any], timestamp: FloatInt | None = None) -> None: ...
