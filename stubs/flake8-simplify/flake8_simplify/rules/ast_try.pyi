import ast
from collections.abc import Iterator

from flake8_simplify.registry import Violation

def get_sim105(node: ast.Try) -> Iterator[Violation]: ...
def get_sim107(node: ast.Try) -> Iterator[Violation]: ...
