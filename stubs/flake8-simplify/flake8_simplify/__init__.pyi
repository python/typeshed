import ast
from collections.abc import Generator
from typing import Any, ClassVar

from .utils import add_meta as add_meta

class Visitor(ast.NodeVisitor):
    errors: list[tuple[int, int, str]]
    def __init__(self) -> None: ...

class Plugin:
    name: ClassVar[str]
    version: ClassVar[str]
    def __init__(self, tree: ast.AST) -> None: ...
    def run(self) -> Generator[tuple[int, int, str, type[Any]]]: ...
