from _typeshed import Incomplete
from abc import ABCMeta, abstractmethod
from typing import Any, AnyStr, ClassVar, Final

class BaseTagger(metaclass=ABCMeta):
    @abstractmethod
    def tag(self, text: str, tokenize: bool = True) -> list[tuple[str, str]]: ...

class BaseNPExtractor(metaclass=ABCMeta):
    @abstractmethod
    def extract(self, text: str) -> list[str]: ...

class BaseTokenizer(metaclass=ABCMeta):
    @abstractmethod
    def tokenize(self, text: str) -> list[str]: ...
    def itokenize(self, text: str, *args: Incomplete, **kwargs: Incomplete) -> Incomplete: ...

DISCRETE: Final = "ds"
CONTINUOUS: Final = "co"

class BaseSentimentAnalyzer(metaclass=ABCMeta):
    kind: ClassVar[str]
    def train(self) -> None: ...
    @abstractmethod
    def analyze(self, text: str) -> Any: ...

class BaseParser(metaclass=ABCMeta):
    @abstractmethod
    def parse(self, text: AnyStr) -> Incomplete: ...
