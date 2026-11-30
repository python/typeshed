from kafka.protocol.api_data import ApiData
from kafka.protocol.data_container import DataContainer

class StickyAssignorUserData(ApiData):
    class TopicPartition(DataContainer):
        topic: str
        partitions: list[int]

    previous_assignment: list[TopicPartition]
    generation: int
    def __init__(self, *args, **kw) -> None: ...
