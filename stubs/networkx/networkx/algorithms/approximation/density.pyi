from typing import Any, Literal, Protocol, TypeAlias, type_check_only

from networkx.classes.graph import Graph, _Node
from networkx.utils.backends import _dispatchable

_Algorithm: TypeAlias = Literal["greedy++", "fista"]

@type_check_only
class _DensityAlgorithm(Protocol):
    def __call__(self, G: Graph[_Node, Any, Any], iterations: int, /) -> tuple[float, set[_Node]]: ...

__all__ = ["densest_subgraph"]

ALGORITHMS: dict[_Algorithm, _DensityAlgorithm]

@_dispatchable
def densest_subgraph(
    G: Graph[_Node, Any, Any], iterations: int = 1, *, method: _Algorithm = "fista"
) -> tuple[float, set[_Node]]: ...
