import ast
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from typing import Any, NamedTuple, TypeVar

class Violation(NamedTuple):
    node: ast.expr | ast.stmt
    message: str

@dataclass(frozen=True)
class Rule:
    code: str
    node_type: type[ast.AST]
    check: Callable[[Any], Iterator[Violation]]

_Node = TypeVar("_Node", bound=ast.AST)

def rule(
    code: str, node_type: type[_Node]
) -> Callable[[Callable[[_Node], Iterator[Violation]]], Callable[[_Node], Iterator[Violation]]]: ...
def get_rules() -> dict[type[ast.AST], list[Rule]]: ...
