import ast
from collections.abc import Iterator

from flake8_simplify.registry import Violation

def get_sim904(node: ast.Assign) -> Iterator[Violation]: ...
def get_sim909(node: ast.Assign) -> Iterator[Violation]: ...
