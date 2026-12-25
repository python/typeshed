from typing import Final

from . import icalendar as icalendar, vcard as vcard
from .base import Component, readComponents as readComponents, readOne as readOne

VERSION: Final[str]

def iCalendar() -> Component: ...
def vCard() -> Component: ...
