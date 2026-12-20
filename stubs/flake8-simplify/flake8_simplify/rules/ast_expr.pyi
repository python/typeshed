import ast
from collections.abc import Iterator

from flake8_simplify.registry import Violation

def get_sim112(node: ast.Expr) -> Iterator[Violation]: ...
