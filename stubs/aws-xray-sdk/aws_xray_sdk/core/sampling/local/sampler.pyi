from collections.abc import Mapping
from typing import TypedDict, type_check_only
from typing_extensions import NotRequired

from .sampling_rule import _Rule

@type_check_only
class _SamplingRule(TypedDict):
    version: int
    default: _Rule
    rules: NotRequired[list[_Rule]]

local_sampling_rule: _SamplingRule
SUPPORTED_RULE_VERSION: tuple[int, ...]

class LocalSampler:
    def __init__(self, rules: _SamplingRule = ...) -> None: ...
    def should_trace(self, sampling_req: Mapping[str, str | None] | None = None) -> bool: ...
    def load_local_rules(self, rules: _SamplingRule) -> None: ...
