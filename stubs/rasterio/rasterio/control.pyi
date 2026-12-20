from collections.abc import Sequence
from typing import Literal, TypedDict, type_check_only

@type_check_only
class GroundControlPointDict(TypedDict):
    id: str
    info: str | None
    row: float | int
    col: float | int
    x: float | int
    y: float | int
    z: float | int | None

@type_check_only
class GroundControlPointGeometry(TypedDict):
    type: Literal["Point"]
    coordinates: Sequence[float | int]

@type_check_only
class GroundControlPointFeature(TypedDict):
    id: str
    type: Literal["Feature"]
    geometry: GroundControlPointGeometry
    properties: GroundControlPointDict

class GroundControlPoint:
    id: str
    info: str | None
    row: float | int
    col: float | int
    x: float | int
    y: float | int
    z: float | int | None
    def __init__(
        self,
        row: float | int | None = None,
        col: float | int | None = None,
        x: float | int | None = None,
        y: float | int | None = None,
        z: float | int | None = None,
        id: str | None = None,
        info: str | None = None,
    ) -> None: ...
    def asdict(self) -> GroundControlPointDict: ...
    @property
    def __geo_interface__(self) -> GroundControlPointFeature: ...
