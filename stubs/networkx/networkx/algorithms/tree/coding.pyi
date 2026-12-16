from _typeshed import Incomplete
from collections.abc import Iterable
from typing_extensions import TypeAlias

from networkx.classes.graph import Graph, _Node
from networkx.exception import NetworkXException
from networkx.utils.backends import _dispatchable

__all__ = ["from_nested_tuple", "from_prufer_sequence", "NotATree", "to_nested_tuple", "to_prufer_sequence"]

_NestedTuple: TypeAlias = tuple[_NestedTuple, ...]

class NotATree(NetworkXException): ...

@_dispatchable
def to_nested_tuple(T: Graph[_Node], root: _Node, canonical_form: bool = False) -> tuple[Incomplete, ...]: ...
@_dispatchable
def from_nested_tuple(sequence: _NestedTuple, sensible_relabeling: bool = False) -> Graph[Incomplete]: ...
@_dispatchable
def to_prufer_sequence(T: Graph[_Node]) -> list[Incomplete]: ...
@_dispatchable
def from_prufer_sequence(sequence: Iterable[Incomplete]) -> Graph[Incomplete]: ...
