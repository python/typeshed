from typing_extensions import assert_type

import networkx as nx
import numpy as np
from networkx.algorithms.approximation import density
from networkx.algorithms.community import local
from networkx.classes.graphviews import generic_graph_view
from networkx.classes.reportviews import DegreeView, DiDegreeView

# Test covariant dict type for `pos` in nx_latex functions
G: "nx.Graph[int]" = nx.Graph([(1, 2), (2, 3), (3, 4)])
nx.to_latex_raw(G, pos=nx.spring_layout(G, seed=42))  # OK: dict[node, ndarray]
pos1: dict[int, tuple[int, int]] = {1: (1, 2), 2: (3, 4), 3: (5, 6), 4: (7, 8)}
nx.to_latex_raw(G, pos=pos1)  # OK: dict[node, 2-tuple]
pos2: dict[int, str] = {1: "(1, 2)", 2: "(3, 4)", 3: "(5, 6)", 4: "(7, 8)"}
nx.to_latex_raw(G, pos=pos2)  # OK: dict[node, str]
pos3: dict[int, int] = {1: 1, 2: 3, 3: 5, 4: 7}
nx.to_latex_raw(G, pos=pos3)  # type: ignore # dict keys must be str or collection

# A string can identify a single node or a collection of nodes.
G_str = nx.Graph[str]()
di_degree_view = DiDegreeView(G_str)
assert_type(di_degree_view(), DiDegreeView[str])
assert_type(di_degree_view(None), DiDegreeView[str])
assert_type(di_degree_view(""), int | DiDegreeView[str])
assert_type(di_degree_view([""]), DiDegreeView[str])
assert_type(di_degree_view({""}), DiDegreeView[str])

degree_view = DegreeView(G_str)
assert_type(degree_view(), DegreeView[str])
assert_type(degree_view(None), DegreeView[str])
assert_type(degree_view(""), int | DegreeView[str])
assert_type(degree_view([""]), DegreeView[str])
assert_type(degree_view({""}), DegreeView[str])

# Concrete Graph/DiGraph types should be accepted (regression test for #12186).
D_str: nx.DiGraph[str] = nx.DiGraph()
assert_type(generic_graph_view(G), nx.Graph[int])
assert_type(nx.reverse_view(D_str), nx.DiGraph[str])
assert_type(nx.convert_node_labels_to_integers(G_str), nx.Graph[int])
assert_type(nx.reverse(D_str), nx.DiGraph[str])
assert_type(nx.from_numpy_array(np.zeros((2, 2)), create_using=nx.DiGraph[int]), nx.DiGraph[int])
assert_type(density.ALGORITHMS["fista"](G, 1), tuple[float, set[int]])
assert_type(density.ALGORITHMS["greedy++"](G_str, 1), tuple[float, set[str]])
assert_type(density.densest_subgraph(G_str, 1), tuple[float, set[str]])
local.ALGORITHMS["clauset"](G_str, "a", None)
