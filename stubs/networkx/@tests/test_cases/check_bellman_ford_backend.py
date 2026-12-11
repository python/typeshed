from typing_extensions import assert_type

from networkx import Graph, single_source_bellman_ford

_AllTargets = tuple[dict[str, float], dict[str, list[str]]]
_OneTarget = tuple[float, list[str]]


def check_bellman_ford_backend(graph: Graph[str], target: str | None) -> None:
    assert_type(single_source_bellman_ford(graph, "source"), _AllTargets)
    assert_type(single_source_bellman_ford(graph, "source", backend=None), _AllTargets)
    assert_type(single_source_bellman_ford(graph, "source", target, backend=None), _AllTargets | _OneTarget)
    assert_type(single_source_bellman_ford(graph, "source", backend="networkx"), _AllTargets | _OneTarget)
    single_source_bellman_ford(graph, "source", backend=None, backend_specific_kwarg=0)  # type: ignore[call-overload]
