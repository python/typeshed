from _typeshed import FloatInt, Incomplete

from networkx.algorithms.flow.utils import _CapacityFunc
from networkx.classes.digraph import DiGraph
from networkx.classes.graph import Graph, _Node
from networkx.utils.backends import _dispatchable

__all__ = ["boykov_kolmogorov"]

@_dispatchable
def boykov_kolmogorov(
    G: Graph[_Node],
    s: _Node,
    t: _Node,
    capacity: str | _CapacityFunc[_Node] = "capacity",
    residual: Graph[_Node] | None = None,
    value_only: bool = False,
    cutoff: FloatInt | None = None,
) -> DiGraph[Incomplete]: ...
