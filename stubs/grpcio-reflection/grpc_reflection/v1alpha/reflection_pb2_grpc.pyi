from typing import Final

import grpc
from grpc import aio
from grpc_reflection.v1alpha import reflection_pb2

GRPC_GENERATED_VERSION: Final[str]
GRPC_VERSION: Final[str]

class ServerReflectionStub:
    ServerReflectionInfo: grpc.StreamStreamMultiCallable[
        reflection_pb2.ServerReflectionRequest, reflection_pb2.ServerReflectionResponse
    ]
    def __init__(self, channel: grpc.Channel) -> None: ...

class ServerReflectionServicer:
    def ServerReflectionInfo(self, request_iterator, context): ...

def add_ServerReflectionServicer_to_server(servicer: ServerReflectionServicer, server: grpc.Server | aio.Server) -> None: ...

class ServerReflection:
    @staticmethod
    def ServerReflectionInfo(
        request_iterator,
        target,
        options=(),
        channel_credentials=None,
        call_credentials=None,
        insecure=False,
        compression=None,
        wait_for_ready=None,
        timeout=None,
        metadata=None,
    ): ...
