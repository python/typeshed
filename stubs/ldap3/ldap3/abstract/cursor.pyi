from _typeshed import Incomplete
from collections.abc import Iterator
from typing import Generic, NamedTuple, SupportsIndex, overload
from typing_extensions import TypeVar

from .entry import Entry, EntryBase, WritableEntry

_EntryT = TypeVar("_EntryT", bound=EntryBase, default=EntryBase)

class Operation(NamedTuple):
    request: Incomplete
    result: Incomplete
    response: Incomplete

class Cursor(Generic[_EntryT]):
    connection: Incomplete
    get_operational_attributes: Incomplete
    definition: Incomplete
    attributes: Incomplete
    controls: Incomplete
    execution_time: Incomplete
    entries: list[_EntryT]
    schema: Incomplete
    def __init__(
        self,
        connection,
        object_def,
        get_operational_attributes: bool = False,
        attributes=None,
        controls=None,
        auxiliary_class=None,
    ) -> None: ...
    def __iter__(self) -> Iterator[_EntryT]: ...

    @overload
    def __getitem__(self, item: SupportsIndex | str) -> _EntryT: ...
    @overload
    def __getitem__(self, item: slice) -> list[_EntryT]: ...

    def __len__(self) -> int: ...
    def __bool__(self) -> bool: ...
    def match_dn(self, dn) -> list[_EntryT]: ...
    def match(self, attributes, value) -> list[_EntryT]: ...
    def remove(self, entry) -> None: ...
    @property
    def operations(self): ...
    @property
    def errors(self): ...
    @property
    def failed(self): ...

class Reader(Cursor[Entry]):
    entry_class: Incomplete
    attribute_class: Incomplete
    entry_initial_status: Incomplete
    sub_tree: Incomplete
    base: Incomplete
    dereference_aliases: Incomplete
    validated_query: Incomplete
    query_filter: Incomplete
    def __init__(
        self,
        connection,
        object_def,
        base,
        query: str = "",
        components_in_and: bool = True,
        sub_tree: bool = True,
        get_operational_attributes: bool = False,
        attributes=None,
        controls=None,
        auxiliary_class=None,
    ) -> None: ...

    @property
    def query(self): ...
    @query.setter
    def query(self, value) -> None: ...

    @property
    def components_in_and(self): ...
    @components_in_and.setter
    def components_in_and(self, value) -> None: ...

    def clear(self) -> None: ...
    execution_time: Incomplete
    def reset(self) -> None: ...
    def search(self, attributes=None) -> list[Entry]: ...
    def search_object(self, entry_dn=None, attributes=None) -> Entry | None: ...
    def search_level(self, attributes=None) -> list[Entry]: ...
    def search_subtree(self, attributes=None) -> list[Entry]: ...
    def search_paged(self, paged_size, paged_criticality: bool = True, generator: bool = True, attributes=None): ...

class Writer(Cursor[WritableEntry]):
    entry_class: Incomplete
    attribute_class: Incomplete
    entry_initial_status: Incomplete
    @staticmethod
    def from_cursor(cursor, connection=None, object_def=None, custom_validator=None) -> Writer: ...
    @staticmethod
    def from_response(connection, object_def, response=None) -> Writer: ...
    dereference_aliases: Incomplete
    def __init__(
        self,
        connection,
        object_def,
        get_operational_attributes: bool = False,
        attributes=None,
        controls=None,
        auxiliary_class=None,
    ) -> None: ...
    execution_time: Incomplete
    def commit(self, refresh: bool = True): ...
    def discard(self) -> None: ...
    def new(self, dn) -> WritableEntry: ...
    def refresh_entry(self, entry, tries: int = 4, seconds: int = 2): ...
