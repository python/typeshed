from _typeshed import ReadableBuffer, SupportsRead, SupportsWrite
from collections.abc import Callable, Container, Iterator, Mapping
from typing import Any, Literal, TypeAlias, overload

class ParsingInterrupted(Exception): ...

# dict as attribute value is exclusive to xmlns: https://github.com/bigpick/xmltodict/commit/22541b4874365cb8d2397f23087a866b3081fd9c
_AttrValue: TypeAlias = str | dict[str, str]
_AttrDict: TypeAlias = dict[str, _AttrValue]

# Dictionary keys are either XML names or whatever key an earlier
# postprocessor invocation returned. So keys are usually strings.
# Strictly speaking, upstream allows non-string keys. But allowing them
# in the signature would unduly burden all implementors, who would all
# have to accept non-string keys to pass their typechecks.
# So to keep the common case easy, annotate keys as `str`.
_PostprocessorValue: TypeAlias = str | dict[str, Any] | None
_CallbackPath: TypeAlias = list[tuple[str, _AttrDict | None]]
_ForceCDataCallback: TypeAlias = Callable[[_CallbackPath, str, str], bool]
# force_list runs after the postprocessor, which may return any object.
_ForceListCallback: TypeAlias = Callable[[_CallbackPath, str, object], bool]

class _DictSAXHandler:
    path: list[tuple[str, _AttrDict | None]]
    stack: list[tuple[_AttrDict | None, list[str]]]
    data: list[str]
    item: _AttrDict | None
    item_depth: int
    xml_attribs: bool
    item_callback: Callable[[list[tuple[str, _AttrDict | None]], str | _AttrDict | None], bool]
    attr_prefix: str
    cdata_key: str
    force_cdata: bool | Container[str] | _ForceCDataCallback
    cdata_separator: str
    postprocessor: Callable[[list[tuple[str, _AttrDict | None]], str, _PostprocessorValue], tuple[str, object] | None] | None
    dict_constructor: type
    strip_whitespace: bool
    namespace_separator: str
    namespaces: Mapping[str, str | None] | None
    namespace_declarations: dict[str, str]
    force_list: bool | Container[str] | _ForceListCallback | None
    comment_key: str
    def __init__(
        self,
        item_depth: int = 0,
        item_callback: Callable[[list[tuple[str, _AttrDict | None]], str | _AttrDict | None], bool] = ...,
        xml_attribs: bool = True,
        attr_prefix: str = "@",
        cdata_key: str = "#text",
        force_cdata: bool | Container[str] | _ForceCDataCallback = False,
        cdata_separator: str = "",
        postprocessor: (
            Callable[[list[tuple[str, _AttrDict | None]], str, _PostprocessorValue], tuple[str, object] | None] | None
        ) = None,
        dict_constructor: type = ...,
        strip_whitespace: bool = True,
        namespace_separator: str = ":",
        namespaces: Mapping[str, str | None] | None = None,
        force_list: bool | Container[str] | _ForceListCallback | None = None,
        comment_key: str = "#comment",
    ) -> None: ...
    def startNamespaceDecl(self, prefix: str, uri: str) -> None: ...
    def startElement(self, full_name: str, attrs: dict[str, str] | list[str]) -> None: ...
    def endElement(self, full_name: str) -> None: ...
    def characters(self, data: str) -> None: ...
    def comments(self, data: str) -> None: ...
    def push_data(self, item: _AttrDict | None, key: str, data: str) -> _AttrDict: ...

@overload
def parse(
    xml_input: str | ReadableBuffer | SupportsRead[bytes] | Iterator[str | ReadableBuffer],
    encoding: str | None = None,
    expat: Any = ...,
    process_namespaces: bool = False,
    namespace_separator: str = ":",
    disable_entities: bool = True,
    process_comments: bool = False,
    *,
    item_depth: Literal[0] = 0,
    item_callback: Callable[[list[tuple[str, _AttrDict | None]], str | _AttrDict | None], bool] = ...,
    xml_attribs: bool = True,
    attr_prefix: str = "@",
    cdata_key: str = "#text",
    force_cdata: bool | Container[str] | _ForceCDataCallback = False,
    cdata_separator: str = "",
    postprocessor: (
        Callable[[list[tuple[str, _AttrDict | None]], str, _PostprocessorValue], tuple[str, object] | None] | None
    ) = None,
    dict_constructor: type = ...,
    strip_whitespace: bool = True,
    namespaces: Mapping[str, str | None] | None = None,
    force_list: bool | Container[str] | _ForceListCallback | None = None,
    comment_key: str = "#comment",
) -> dict[str, Any]: ...
@overload
def parse(
    xml_input: str | ReadableBuffer | SupportsRead[bytes] | Iterator[str | ReadableBuffer],
    encoding: str | None = None,
    expat: Any = ...,
    process_namespaces: bool = False,
    namespace_separator: str = ":",
    disable_entities: bool = True,
    process_comments: bool = False,
    *,
    item_depth: int,
    item_callback: Callable[[list[tuple[str, _AttrDict | None]], str | _AttrDict | None], bool] = ...,
    xml_attribs: bool = True,
    attr_prefix: str = "@",
    cdata_key: str = "#text",
    force_cdata: bool | Container[str] | _ForceCDataCallback = False,
    cdata_separator: str = "",
    postprocessor: (
        Callable[[list[tuple[str, _AttrDict | None]], str, _PostprocessorValue], tuple[str, object] | None] | None
    ) = None,
    dict_constructor: type = ...,
    strip_whitespace: bool = True,
    namespaces: Mapping[str, str | None] | None = None,
    force_list: bool | Container[str] | _ForceListCallback | None = None,
    comment_key: str = "#comment",
) -> dict[str, Any] | None: ...

@overload
def unparse(
    input_dict: Mapping[str, Any],
    output: SupportsWrite[bytes] | SupportsWrite[str],
    encoding: str = "utf-8",
    full_document: bool = True,
    short_empty_elements: bool = False,
    comment_key: str = "#comment",
    *,
    bytes_errors: str = "replace",
    attr_prefix: str = "@",
    cdata_key: str = "#text",
    depth: int = 0,
    # preprocessor is called like (preprocessor(key, value) for key, value in input_dict.items()).
    # It is expected to return its input, or a modification thereof
    preprocessor: Callable[[str, Any], tuple[str, Any]] | None = None,
    pretty: bool = False,
    newl: str = "\n",
    indent: str | int = "\t",
    namespace_separator: str = ":",
    namespaces: Mapping[str, str | None] | None = None,
    expand_iter: str | None = None,
) -> None: ...
@overload
def unparse(
    input_dict: Mapping[str, Any],
    output: None = None,
    encoding: str = "utf-8",
    full_document: bool = True,
    short_empty_elements: bool = False,
    comment_key: str = "#comment",
    *,
    bytes_errors: str = "replace",
    attr_prefix: str = "@",
    cdata_key: str = "#text",
    depth: int = 0,
    # preprocessor is called like (preprocessor(key, value) for key, value in input_dict.items()).
    # It is expected to return its input, or a modification thereof
    preprocessor: Callable[[str, Any], tuple[str, Any]] | None = None,
    pretty: bool = False,
    newl: str = "\n",
    indent: str | int = "\t",
    namespace_separator: str = ":",
    namespaces: Mapping[str, str | None] | None = None,
    expand_iter: str | None = None,
) -> str: ...
