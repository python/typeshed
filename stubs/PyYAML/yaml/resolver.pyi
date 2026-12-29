from _typeshed import Incomplete
from collections.abc import Iterable
from re import Pattern
from typing import Any, Final, TypeAlias, overload

from yaml.error import YAMLError
from yaml.nodes import MappingNode, Node, ScalarNode, SequenceNode

# A path resolver element: a node check (node class, tag or None) and an index check
_PathElement: TypeAlias = tuple[type[Node] | str | None, str | int | None]
_PathResolverKey: TypeAlias = tuple[tuple[_PathElement, ...], type[Node] | None]

class ResolverError(YAMLError): ...

class BaseResolver:
    DEFAULT_SCALAR_TAG: Final = "tag:yaml.org,2002:str"
    DEFAULT_SEQUENCE_TAG: Final = "tag:yaml.org,2002:seq"
    DEFAULT_MAPPING_TAG: Final = "tag:yaml.org,2002:map"
    yaml_implicit_resolvers: dict[str | None, list[tuple[str, Pattern[str]]]]
    yaml_path_resolvers: dict[_PathResolverKey, str]
    resolver_exact_paths: list[dict[type[Node] | None, str]]
    resolver_prefix_paths: list[list[_PathResolverKey]]
    def __init__(self) -> None: ...
    @classmethod
    def add_implicit_resolver(cls, tag: str, regexp: Pattern[str], first: Iterable[str | None] | None) -> None: ...
    @classmethod
    def add_path_resolver(cls, tag: str, path: Iterable[Incomplete], kind: type | None = None) -> None: ...
    def descend_resolver(self, current_node: Node | None, current_index: Node | int | None) -> None: ...
    def ascend_resolver(self) -> None: ...
    def check_resolver_prefix(
        self,
        depth: int,
        path: tuple[_PathElement, ...],
        kind: type[Node] | None,
        current_node: Node,
        current_index: Node | int | None,
    ) -> bool | None: ...

    # A scalar's implicit flags are indexed, so they must be a pair; collections pass a bool
    @overload
    def resolve(self, kind: type[ScalarNode], value: str, implicit: tuple[bool, bool]) -> str: ...
    @overload
    def resolve(self, kind: type[SequenceNode | MappingNode], value: list[Any] | None, implicit: bool) -> str: ...

class Resolver(BaseResolver): ...

__all__ = ["BaseResolver", "Resolver"]
