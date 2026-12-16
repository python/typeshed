from networkx.classes.graph import Graph, _NBunch, _Node
from networkx.utils.backends import _dispatchable

__all__ = ["reciprocity", "overall_reciprocity"]

@_dispatchable
def reciprocity(G: Graph[_Node], nodes: _NBunch[_Node] = None) -> float | dict[_Node, float | None]: ...
@_dispatchable
def overall_reciprocity(G: Graph[_Node]) -> float: ...
