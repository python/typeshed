from collections.abc import Callable

from simplejson.decoder import JSONDecoder
from simplejson.errors import JSONDecodeError as JSONDecodeError

def make_scanner(context: JSONDecoder) -> Callable[[str, int], tuple[bool, int]]: ...

__all__ = ["make_scanner", "JSONDecodeError"]
