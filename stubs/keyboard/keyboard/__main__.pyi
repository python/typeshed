from collections.abc import Callable

from ._keyboard_event import KeyboardEvent

def print_event_json(event: KeyboardEvent) -> None: ...

parse_event_json: Callable[[str], KeyboardEvent]
