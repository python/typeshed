import ast
from argparse import Namespace
from collections.abc import Container, Generator
from typing import Any, Final

rst_prefix: Final = "RST"
rst_fail_load: Final = 900
rst_fail_lint: Final = 903
code_mapping_info: Final[dict[str, int]]
code_mapping_warning: Final[dict[str, int]]
code_mapping_error: Final[dict[str, int]]
code_mapping_severe: Final[dict[str, int]]
code_mappings_by_level: Final[dict[int, dict[str, int]]]

def code_mapping(
    level: int,
    msg: str,
    extra_directives: Container[str],
    extra_roles: Container[str],
    extra_substitutions: Container[str],
    default: int = ...,
) -> int: ...

class reStructuredTextChecker:
    name: str
    version: str
    tree: ast.AST
    filename: str
    def __init__(self, tree: ast.AST, filename: str = ...) -> None: ...
    @classmethod
    def add_options(cls, parser: Any) -> None: ...
    @classmethod
    def parse_options(cls, options: Namespace) -> None: ...
    def run(self) -> Generator[tuple[int, int, str, type[reStructuredTextChecker]]]: ...
