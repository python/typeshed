from __future__ import annotations

from typing_extensions import assert_type

import networkx as nx

# dict-of-lists and dict-of-sets adjacency, built before the call
dol = {0: [1, 2], 1: [2]}
assert_type(nx.Graph(dol), "nx.Graph[int]")
assert_type(nx.DiGraph(dol), "nx.DiGraph[int]")
assert_type(nx.from_dict_of_lists(dol), "nx.Graph[int]")
dos = {"a": {"b", "c"}}
assert_type(nx.Graph(dos), "nx.Graph[str]")

nx.from_dict_of_lists({0: 1})  # type: ignore
