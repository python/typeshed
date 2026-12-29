import ast
from collections.abc import Iterator

from flake8_simplify.registry import Violation

def get_sim117(node: ast.With) -> Iterator[Violation]: ...
