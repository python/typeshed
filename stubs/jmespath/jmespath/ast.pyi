from typing import Literal, TypeAlias, TypedDict, TypeVar, type_check_only
from typing_extensions import NotRequired

_NodeType: TypeAlias = Literal[
    "comparator",
    "current",
    "expref",
    "function_expression",
    "field",
    "filter_projection",
    "flatten",
    "identity",
    "index_expression",
    "key_val_pair",
    "multi_select_dict",
    "multi_select_list",
    "or_expression",
    "and_expression",
    "not_expression",
    "pipe",
    "projection",
    "subexpression",
    "value_projection",
]

@type_check_only
class _ExpressionNode(TypedDict):
    type: _NodeType
    children: list[_ASTNode]
    value: NotRequired[str]

@type_check_only
class _IndexNode(TypedDict):
    type: Literal["index"]
    children: list[_ASTNode]
    value: int

@type_check_only
class _LiteralNode(TypedDict):
    type: Literal["literal"]
    children: list[_ASTNode]
    value: object

@type_check_only
class _SliceNode(TypedDict):
    type: Literal["slice"]
    children: list[int | None]

_ASTNode: TypeAlias = _ExpressionNode | _IndexNode | _LiteralNode | _SliceNode

_NodeT = TypeVar("_NodeT", bound=_ASTNode)

def comparator(name: str, first: _ASTNode, second: _ASTNode) -> _ExpressionNode: ...
def current_node() -> _ExpressionNode: ...
def expref(expression: _ASTNode) -> _ExpressionNode: ...
def function_expression(name: str, args: list[_NodeT]) -> _ExpressionNode: ...
def field(name: str) -> _ExpressionNode: ...
def filter_projection(left: _ASTNode, right: _ASTNode, comparator: _ASTNode) -> _ExpressionNode: ...
def flatten(node: _ASTNode) -> _ExpressionNode: ...
def identity() -> _ExpressionNode: ...
def index(index: int) -> _IndexNode: ...
def index_expression(children: list[_NodeT]) -> _ExpressionNode: ...
def key_val_pair(key_name: str, node: _ASTNode) -> _ExpressionNode: ...
def literal(literal_value: object) -> _LiteralNode: ...
def multi_select_dict(nodes: list[_NodeT]) -> _ExpressionNode: ...
def multi_select_list(nodes: list[_NodeT]) -> _ExpressionNode: ...
def or_expression(left: _ASTNode, right: _ASTNode) -> _ExpressionNode: ...
def and_expression(left: _ASTNode, right: _ASTNode) -> _ExpressionNode: ...
def not_expression(expr: _ASTNode) -> _ExpressionNode: ...
def pipe(left: _ASTNode, right: _ASTNode) -> _ExpressionNode: ...
def projection(left: _ASTNode, right: _ASTNode) -> _ExpressionNode: ...
def subexpression(children: list[_NodeT]) -> _ExpressionNode: ...
def slice(start: int | None, end: int | None, step: int | None) -> _SliceNode: ...
def value_projection(left: _ASTNode, right: _ASTNode) -> _ExpressionNode: ...
