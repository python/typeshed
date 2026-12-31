from collections.abc import Generator
from typing import Any, Literal, overload

from networkx.algorithms.shortest_paths.weighted import _WeightFunc
from networkx.classes.graph import Graph, _Node
from networkx.utils.backends import _dispatchable

__all__ = ["bridges", "has_bridges", "local_bridges"]

@_dispatchable
def bridges(G: Graph[_Node], root: _Node | None = None) -> Generator[tuple[_Node, _Node]]: ...
@_dispatchable
def has_bridges(G: Graph[_Node], root: _Node | None = None) -> bool: ...

@overload
def local_bridges(
    G: Graph[_Node],
    with_span: Literal[True] = True,
    weight: str | _WeightFunc[_Node] | None = None,
    *,
    backend: str | None = None,
    **backend_kwargs: Any,
) -> Generator[tuple[_Node, _Node, float | int]]: ...
@overload
def local_bridges(
    G: Graph[_Node],
    with_span: Literal[False],
    weight: str | _WeightFunc[_Node] | None = None,
    *,
    backend: str | None = None,
    **backend_kwargs: Any,
) -> Generator[tuple[_Node, _Node]]: ...
@overload
def local_bridges(
    G: Graph[_Node],
    with_span: bool,
    weight: str | _WeightFunc[_Node] | None = None,
    *,
    backend: str | None = None,
    **backend_kwargs: Any,
) -> Generator[tuple[_Node, _Node] | tuple[_Node, _Node, float | int]]: ...
