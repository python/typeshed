from email.headerregistry import AddressHeader, BaseHeader, HeaderRegistry, UniqueAddressHeader, UnstructuredHeader
from typing import Any, ClassVar
from typing_extensions import assert_type


class CustomHeader:
    max_count: ClassVar[int] = 2

    @classmethod
    def parse(cls, value: str, kwds: dict[str, Any]) -> None:
        UnstructuredHeader.parse(value, kwds)


registry = HeaderRegistry(default_class=UniqueAddressHeader)
registry.map_to_type("X-Address", AddressHeader)
registry.map_to_type("X-Unique-Address", UniqueAddressHeader)
registry.map_to_type("X-Custom", CustomHeader)
assert_type(registry("X-Custom", "example"), BaseHeader)
assert_type(registry("X-Custom", "example").max_count, int | None)
registry.map_to_type("X-Invalid", object)  # type: ignore[arg-type]
