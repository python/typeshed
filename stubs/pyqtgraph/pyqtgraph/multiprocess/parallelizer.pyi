from _typeshed import Incomplete
from collections.abc import Iterable, Iterator, Sequence

class CanceledError(Exception): ...

class Parallelize:
    showProgress: bool
    progressDlg: Incomplete
    workers: int
    tasks: list[Incomplete]
    reseed: bool
    kwds: dict[str, Incomplete]
    def __init__(
        self,
        tasks: Iterable[Incomplete] | None = None,
        workers: int | None = None,
        block: bool = True,
        progressDialog=None,
        randomReseed: bool = True,
        # Picklable objects or proxies to share with the workers; each becomes an attribute of the `Tasker`.
        **kwds,
    ) -> None: ...
    proc: Incomplete
    def __enter__(self) -> Tasker: ...
    def __exit__(self, *exc_info: object) -> None: ...
    progress: Incomplete
    def runSerial(self) -> Tasker: ...
    childs: list[Incomplete]
    exitCodes: list[int]
    def runParallel(self) -> Tasker: ...
    @staticmethod
    def suggestedWorkerCount() -> int: ...

class Tasker:
    proc: Incomplete
    par: Parallelize
    tasks: Sequence[Incomplete]
    def __init__(self, parallelizer: Parallelize, process, tasks: Sequence[Incomplete], kwds) -> None: ...
    index: int
    def __iter__(self) -> Iterator[Incomplete]: ...
    def process(self) -> None: ...
    def numWorkers(self) -> int: ...
    # The extra keyword arguments given to `Parallelize`, e.g. `results`.
    def __getattr__(self, name: str): ...
