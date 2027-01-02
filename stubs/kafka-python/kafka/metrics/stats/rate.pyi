from collections.abc import Iterable
from typing import Final

from kafka.metrics.measurable_stat import AbstractMeasurableStat
from kafka.metrics.metric_config import MetricConfig
from kafka.metrics.stats.sampled_stat import AbstractSampledStat

class TimeUnit:
    NANOSECONDS: Final = 0
    MICROSECONDS: Final = 1
    MILLISECONDS: Final = 2
    SECONDS: Final = 3
    MINUTES: Final = 4
    HOURS: Final = 5
    DAYS: Final = 6
    @staticmethod
    def get_name(time_unit: str) -> int: ...

class Rate(AbstractMeasurableStat):
    __slots__ = ("_stat", "_unit")
    def __init__(self, time_unit: int = 3, sampled_stat: AbstractSampledStat | None = None) -> None: ...
    # At runtime this always raises KeyError for the numeric units that convert() accepts,
    # because it passes them to TimeUnit.get_name(), which looks up unit names.
    def unit_name(self) -> int: ...
    def record(self, config: MetricConfig, value: float, time_ms: float) -> None: ...
    def measure(self, config: MetricConfig, now: float) -> float: ...
    def window_size(self, config: MetricConfig, now: float) -> float: ...
    def convert(self, time_ms: float) -> float: ...

class SampledTotal(AbstractSampledStat):
    __slots__ = ("_initial_value", "_samples", "_current")
    def __init__(self, initial_value: None = None) -> None: ...
    def update(self, sample: AbstractSampledStat.Sample, config: MetricConfig, value: float, time_ms: float) -> None: ...
    def combine(self, samples: Iterable[AbstractSampledStat.Sample], config: MetricConfig, now: float) -> float: ...
