from collections.abc import Sequence
from typing import Any
from typing_extensions import Self

class RPC:
    height_off: float | int
    height_scale: float | int
    lat_off: float | int
    lat_scale: float | int
    line_den_coeff: Sequence[float | int]
    line_num_coeff: Sequence[float | int]
    line_off: float | int
    line_scale: float | int
    long_off: float | int
    long_scale: float | int
    samp_den_coeff: Sequence[float | int]
    samp_num_coeff: Sequence[float | int]
    samp_off: float | int
    samp_scale: float | int
    err_bias: float | int | None
    err_rand: float | int | None
    def __init__(
        self,
        height_off: float | int,
        height_scale: float | int,
        lat_off: float | int,
        lat_scale: float | int,
        line_den_coeff: Sequence[float | int],
        line_num_coeff: Sequence[float | int],
        line_off: float | int,
        line_scale: float | int,
        long_off: float | int,
        long_scale: float | int,
        samp_den_coeff: Sequence[float | int],
        samp_num_coeff: Sequence[float | int],
        samp_off: float | int,
        samp_scale: float | int,
        err_bias: float | int | None = None,
        err_rand: float | int | None = None,
    ) -> None: ...
    def to_dict(self) -> dict[str, Any]: ...
    def to_gdal(self) -> dict[str, str]: ...
    @classmethod
    def from_gdal(cls, rpcs: dict[str, str]) -> Self: ...
