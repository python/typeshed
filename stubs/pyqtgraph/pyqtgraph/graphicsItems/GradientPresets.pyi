from typing import Literal, TypeAlias, TypedDict, type_check_only

__all__ = ["Gradients"]

# (position along the gradient, RGB or RGBA color)
_GradientTick: TypeAlias = tuple[float, tuple[int, int, int] | tuple[int, int, int, int]]

@type_check_only
class _GradientPreset(TypedDict):
    ticks: list[_GradientTick]
    mode: Literal["rgb", "hsv"]

Gradients: dict[str, _GradientPreset]
