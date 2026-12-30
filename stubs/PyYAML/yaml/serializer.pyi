from collections.abc import Mapping
from typing import ClassVar

from yaml.error import YAMLError
from yaml.nodes import Node

class SerializerError(YAMLError): ...

class Serializer:
    ANCHOR_TEMPLATE: ClassVar[str]
    use_encoding: str | None
    use_explicit_start: bool | None
    use_explicit_end: bool | None
    use_version: tuple[int, int] | None
    use_tags: Mapping[str, str] | None
    serialized_nodes: dict[Node, bool]
    anchors: dict[Node, str | None]
    last_anchor_id: int
    closed: bool | None
    def __init__(
        self,
        encoding: str | None = None,
        explicit_start: bool | None = None,
        explicit_end: bool | None = None,
        version: tuple[int, int] | None = None,
        tags: Mapping[str, str] | None = None,
    ) -> None: ...
    def open(self) -> None: ...
    def close(self) -> None: ...
    def serialize(self, node: Node) -> None: ...
    def anchor_node(self, node: Node) -> None: ...
    def generate_anchor(self, node: Node) -> str: ...
    def serialize_node(self, node: Node, parent: Node | None, index: Node | int | None) -> None: ...

__all__ = ["Serializer", "SerializerError"]
