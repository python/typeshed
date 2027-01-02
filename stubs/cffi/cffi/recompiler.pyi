import io
from _typeshed import Incomplete, StrPath
from typing import Final, TypeAlias

from .cffi_opcode import *
from .error import VerificationError as VerificationError

VERSION_BASE: Final = 9729
VERSION_EMBEDDED: Final = 9985
VERSION_CHAR16CHAR32: Final = 10241
FREE_THREADED_BUILD: Final[int | None]
USE_LIMITED_API: Final[bool]

class GlobalExpr:
    name: str
    address: str
    type_op: CffiOp
    size: int | str
    check_value: int | None
    def __init__(self, name: str, address: str, type_op: CffiOp, size: int | str = 0, check_value: int | None = 0) -> None: ...
    def as_c_expr(self) -> str: ...
    def as_python_expr(self) -> str: ...

class FieldExpr:
    name: str
    field_offset: str
    field_size: str
    fbitsize: int
    field_type_op: CffiOp
    def __init__(self, name: str, field_offset: str, field_size: str, fbitsize: int, field_type_op: CffiOp) -> None: ...
    def as_c_expr(self) -> str: ...
    def as_python_expr(self) -> None: ...
    def as_field_python_expr(self) -> str: ...

class StructUnionExpr:
    name: str
    type_index: int
    flags: str
    size: str
    alignment: int | str
    comment: str | None
    first_field_index: int
    c_fields: list[FieldExpr]
    def __init__(
        self,
        name: str,
        type_index: int,
        flags: str,
        size: str,
        alignment: int | str,
        comment: str | None,
        first_field_index: int,
        c_fields: list[FieldExpr],
    ) -> None: ...
    def as_c_expr(self) -> str: ...
    def as_python_expr(self) -> str: ...

class EnumExpr:
    name: str
    type_index: int
    size: int | str
    signed: int | str
    allenums: str
    def __init__(self, name: str, type_index: int, size: int | str, signed: int | str, allenums: str) -> None: ...
    def as_c_expr(self) -> str: ...
    def as_python_expr(self) -> str: ...

class TypenameExpr:
    name: str
    type_index: int
    def __init__(self, name: str, type_index: int) -> None: ...
    def as_c_expr(self) -> str: ...
    def as_python_expr(self) -> str: ...

class Recompiler:
    ffi: Incomplete
    module_name: str
    target_is_python: bool
    def __init__(self, ffi, module_name: str, target_is_python: bool = False) -> None: ...
    def needs_version(self, ver: int) -> None: ...
    cffi_types: list[Incomplete]
    def collect_type_table(self) -> None: ...
    ALL_STEPS: list[str]
    def collect_step_tables(self) -> None: ...
    def write_source_to_f(self, f, preamble: str) -> None: ...
    def write_c_source_to_f(self, f, preamble: str) -> None: ...
    def write_py_source_to_f(self, f) -> None: ...

NativeIO: TypeAlias = io.StringIO

def make_c_source(ffi, module_name: str, preamble: str, target_c_file, verbose: bool = False): ...
def make_py_source(ffi, module_name: str, target_py_file, verbose: bool = False): ...
def recompile(
    ffi,
    module_name: str | bytes,
    preamble: str | None,
    tmpdir: str = ".",
    call_c_compiler: bool = True,
    c_file=None,
    source_extension: str = ".c",
    extradir: StrPath | None = None,
    compiler_verbose: int = 1,
    target: str | None = None,
    debug: int | None = None,
    uses_ffiplatform: bool = True,
    **kwds,
): ...
