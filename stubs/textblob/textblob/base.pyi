from _typeshed import Incomplete
from abc import ABCMeta, abstractmethod
from typing import Any, AnyStr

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

class BaseSentimentAnalyzer(metaclass=ABCMeta):
    def train(self) -> None: ...
    def analyze(self, text: str) -> Any: ...

class BaseParser(metaclass=ABCMeta):
    @abstractmethod
    def parse(self, text: AnyStr) -> Incomplete: ...
