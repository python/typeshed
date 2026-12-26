from _typeshed import Incomplete
from collections.abc import Sequence
from typing import Any, ClassVar

import numpy as np
from numpy.typing import NDArray

from ...graphicsItems.ROI import PolyLineROI
from ...Point import Point
from ..Node import Node
from .common import CtrlNode, PlottingCtrlNode

class Downsample(CtrlNode):
    nodeName: ClassVar[str]
    uiTemplate: Incomplete
    def processData(self, data: NDArray[Any]) -> NDArray[Any]: ...

class Subsample(CtrlNode):
    nodeName: ClassVar[str]
    uiTemplate: Incomplete
    def processData(self, data: NDArray[Any]) -> NDArray[Any]: ...

class Bessel(CtrlNode):
    nodeName: ClassVar[str]
    uiTemplate: Incomplete
    def processData(self, data: NDArray[Any]) -> NDArray[Any]: ...

class Butterworth(CtrlNode):
    nodeName: ClassVar[str]
    uiTemplate: Incomplete
    def processData(self, data: NDArray[Any]) -> NDArray[Any]: ...

class ButterworthNotch(CtrlNode):
    nodeName: ClassVar[str]
    uiTemplate: Incomplete
    def processData(self, data: NDArray[Any]) -> NDArray[Any]: ...

class Mean(CtrlNode):
    nodeName: ClassVar[str]
    uiTemplate: Incomplete
    def processData(self, data: NDArray[Any]) -> NDArray[Any]: ...

class Median(CtrlNode):
    nodeName: ClassVar[str]
    uiTemplate: Incomplete
    def processData(self, data: NDArray[Any]) -> NDArray[Any]: ...

class Mode(CtrlNode):
    nodeName: ClassVar[str]
    uiTemplate: Incomplete
    def processData(self, data: NDArray[Any]) -> NDArray[Any]: ...

class Denoise(CtrlNode):
    nodeName: ClassVar[str]
    uiTemplate: Incomplete
    def processData(self, data: NDArray[Any]) -> NDArray[Any]: ...

class Gaussian(CtrlNode):
    nodeName: ClassVar[str]
    uiTemplate: Incomplete
    def processData(self, data: NDArray[Any]) -> NDArray[Any]: ...

class Derivative(CtrlNode):
    nodeName: ClassVar[str]
    def processData(self, data: NDArray[Any]) -> NDArray[Any]: ...

class Integral(CtrlNode):
    nodeName: ClassVar[str]
    def processData(self, data: NDArray[Any]) -> NDArray[Any]: ...

class Detrend(CtrlNode):
    nodeName: ClassVar[str]
    def processData(self, data: NDArray[Any]) -> NDArray[Any]: ...

class RemoveBaseline(PlottingCtrlNode):
    nodeName: ClassVar[str]
    line: PolyLineROI
    def __init__(self, name: str) -> None: ...
    def connectToPlot(self, node: Node) -> None: ...
    def disconnectFromPlot(self, plot) -> None: ...  # `plot` is a PlotItem
    # `data` must have an `xvals()` method that returns the position of each sample.
    def processData(self, data): ...
    # Returns the points snapped onto `data`, plus the index of each within it.
    def adjustXPositions(self, pts: Sequence[Point], data: NDArray[Any]) -> tuple[list[Point], list[NDArray[np.intp]]]: ...

class AdaptiveDetrend(CtrlNode):
    nodeName: ClassVar[str]
    uiTemplate: Incomplete
    # `data` must be an array with an `xvals()` method that returns the position of each sample.
    def processData(self, data) -> NDArray[Any]: ...

class HistogramDetrend(CtrlNode):
    nodeName: ClassVar[str]
    uiTemplate: Incomplete
    def processData(self, data: NDArray[Any]) -> NDArray[Any]: ...

class RemovePeriodic(CtrlNode):
    nodeName: ClassVar[str]
    uiTemplate: Incomplete
    # `data` must have an `xvals()` method that returns the time of each sample, and an
    # `asarray()` method.
    def processData(self, data) -> NDArray[np.float64]: ...
