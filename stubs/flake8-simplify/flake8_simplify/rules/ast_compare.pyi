import ast
from collections.abc import Iterator

from flake8_simplify.registry import Violation

def get_sim118(node: ast.Compare) -> Iterator[Violation]: ...
def get_sim300(node: ast.Compare) -> Iterator[Violation]: ...
