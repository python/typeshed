from collections.abc import Iterable
from typing import Any, Generic, Literal, SupportsIndex, TypeVar, overload

from geojson.base import GeoJSON
from geojson.geometry import Geometry

class Feature(GeoJSON):
    def __init__(
        self, id: str | int | None = None, geometry: Geometry | None = None, properties: dict[str, Any] | None = None, **extra
    ) -> None: ...
    def errors(self) -> list[str] | None: ...

_T = TypeVar("_T", bound=GeoJSON, default=Feature | Geometry)

class FeatureCollection(GeoJSON, Generic[_T]):
    features: list[_T]
    def __init__(self, features: Iterable[_T], **extra) -> None: ...
    def errors(self) -> list[str] | None: ...

    @overload
    def __getitem__(self, key: SupportsIndex) -> _T: ...
    @overload
    def __getitem__(self, key: slice | Literal["features"]) -> list[_T]: ...
    @overload
    def __getitem__(self, key: str) -> Any: ...
