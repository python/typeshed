from _typeshed import FloatInt, Incomplete
from collections.abc import Callable
from typing import Any, Literal
from weakref import ReferenceType

__all__ = (
    "_reset",
    "register_reset",
    "CMapSearchPath",
    "T1SearchPath",
    "TTFSearchPath",
    "_FUZZ",
    "allowShortTableRows",
    "allowTTFSubsetting",
    "allowTableBoundsErrors",
    "autoConvertEncoding",
    "autoGenerateMissingTTFName",
    "canvas_baseColor",
    "canvas_basefontname",
    "debug",
    "decimalSymbol",
    "defCWRF",
    "defaultEncoding",
    "defaultGraphicsFontName",
    "defaultImageCaching",
    "defaultPageSize",
    "documentLang",
    "embeddedHyphenation",
    "emptyTableAction",
    "encryptionStrength",
    "eps_preview",
    "eps_preview_transparent",
    "eps_ttf_embed",
    "eps_ttf_embed_uid",
    "errorOnDuplicatePageLabelPage",
    "fsEncodings",
    "hyphenationLang",
    "hyphenationMinWordLength",
    "ignoreContainerActions",
    "imageReaderFlags",
    "invariant",
    "listWrapOnFakeWidth",
    "longTableOptimize",
    "odbc_driver",
    "overlapAttachedSpace",
    "pageCompression",
    "paraFontSizeHeightOffset",
    "pdfComments",
    "pdfMultiLine",
    "platypus_link_underline",
    "renderPMBackend",
    "reserveTTFNotdef",
    "shapeChecking",
    "showBoundary",
    "spaceShrinkage",
    "std14Embed",
    "strikeGap",
    "strikeOffset",
    "strikeWidth",
    "textPaths",
    "toColorCanUse",
    "trustedHosts",
    "trustedSchemes",
    "ttfAsciiReadable",
    "unShapedFontGlob",
    "underlineGap",
    "underlineOffset",
    "underlineWidth",
    "uriWasteReduce",
    "useA85",
    "verbose",
    "warnOnMissingFontGlyphs",
    "wrapA85",
    "xmlParser",
)

def register_reset(
    func: Callable[[], Callable[[], object] | None], callback: Callable[[ReferenceType[Any]], object] | None = None
) -> None: ...
def _reset() -> None: ...

allowTableBoundsErrors: int
shapeChecking: int
defaultEncoding: str
defaultGraphicsFontName: str
pageCompression: int
useA85: int
defaultPageSize: tuple[FloatInt, FloatInt]
defaultImageCaching: int
warnOnMissingFontGlyphs: int
verbose: int
showBoundary: int
emptyTableAction: str
invariant: int
eps_preview_transparent: Incomplete
eps_preview: int
eps_ttf_embed: int
eps_ttf_embed_uid: int
overlapAttachedSpace: int
longTableOptimize: int
autoConvertEncoding: int
_FUZZ: FloatInt
wrapA85: int
fsEncodings: tuple[Literal["utf8"], Literal["cp1252"], Literal["cp430"]]
odbc_driver: str
platypus_link_underline: int
canvas_basefontname: str
allowShortTableRows: int
imageReaderFlags: int
paraFontSizeHeightOffset: int
canvas_baseColor: Incomplete
ignoreContainerActions: int
ttfAsciiReadable: int
pdfMultiLine: int
pdfComments: int
debug: int
listWrapOnFakeWidth: int
underlineWidth: str
underlineOffset: str
underlineGap: str
strikeWidth: str
strikeOffset: str
strikeGap: str
decimalSymbol: str
errorOnDuplicatePageLabelPage: int
autoGenerateMissingTTFName: int
allowTTFSubsetting: list[str]
spaceShrinkage: FloatInt
hyphenationLang: str
uriWasteReduce: int
embeddedHyphenation: int
hyphenationMinWordLength: int
reserveTTFNotdef: int
documentLang: Incomplete
encryptionStrength: int
trustedHosts: list[str] | None
trustedSchemes: list[str]
renderPMBackend: str
xmlParser: str
textPaths: str
toColorCanUse: str
defCWRF: FloatInt
unShapedFontGlob: list[str] | None
std14Embed: bool
T1SearchPath: list[str]
TTFSearchPath: list[str]
CMapSearchPath: list[str]
