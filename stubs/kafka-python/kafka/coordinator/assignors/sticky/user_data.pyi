from kafka.protocol.api_data import ApiData
from kafka.protocol.data_container import DataContainer

class StickyAssignorUserData(ApiData):
    # The nested class and the attributes are created at runtime by the metaclass, from
    # kafka/coordinator/assignors/sticky/StickyAssignorUserData.json.
    class TopicPartition(DataContainer):
        topic: str
        partitions: list[int]

    previous_assignment: list[TopicPartition]
    generation: int
    def __init__(self, *args, **kw) -> None: ...
