# Internal-use module for types shared by multiple modules.
# This does not match a module in docker-py.

from collections.abc import Mapping
from pathlib import Path
from typing import TypeAlias, TypedDict, type_check_only
from typing_extensions import NotRequired

# Type alias for JSON, explained at:
# https://github.com/python/typing/issues/182#issuecomment-1320974824.
JSON: TypeAlias = dict[str, JSON] | list[JSON] | str | float | int | bool | None

_HostPort: TypeAlias = int | list[int] | tuple[str, int] | None
# Mapping is invariant in its key type, so all key combinations need to be listed.
PortBindings: TypeAlias = Mapping[str, _HostPort] | Mapping[int, _HostPort] | Mapping[int | str, _HostPort]

@type_check_only
class ContainerWeightDevice(TypedDict):
    Path: Path
    Weight: int

# See https://docs.docker.com/engine/api/v1.42/#tag/Container/operation/ContainerWait
@type_check_only
class _WaitErrorDetails(TypedDict):
    Message: str

@type_check_only
class WaitContainerResponse(TypedDict):
    StatusCode: int
    Error: NotRequired[_WaitErrorDetails]
