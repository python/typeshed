import ast
from collections.abc import Iterator

from flake8_simplify.registry import Violation

def get_sim120(node: ast.ClassDef) -> Iterator[Violation]: ...
