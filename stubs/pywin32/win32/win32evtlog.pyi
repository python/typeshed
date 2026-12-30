from _typeshed import Incomplete
from collections.abc import Iterable
from typing import Final

import _win32typing
from win32.lib.pywintypes import error as error

def ReadEventLog(
    Handle: _win32typing.PyEVTLOG_HANDLE, Flags: int, Offset: int, Size=..., /
) -> list[_win32typing.PyEventLogRecord]: ...
def ClearEventLog(handle: _win32typing.PyEVTLOG_HANDLE, eventLogName: str, /) -> None: ...
def BackupEventLog(handle, eventLogName: str, /) -> None: ...
def CloseEventLog(handle: _win32typing.PyEVTLOG_HANDLE, /) -> None: ...
def DeregisterEventSource(handle, /) -> None: ...
def NotifyChangeEventLog(handle, handle1, /) -> None: ...
def GetNumberOfEventLogRecords(handle: _win32typing.PyEVTLOG_HANDLE, /) -> int: ...
def GetOldestEventLogRecord(): ...
def OpenEventLog(serverName: str | None, sourceName: str, /) -> _win32typing.PyEVTLOG_HANDLE: ...
def RegisterEventSource(serverName: str | None, sourceName: str, /): ...
def OpenBackupEventLog(serverName: str, fileName: str, /) -> _win32typing.PyEVTLOG_HANDLE: ...
def ReportEvent(
    EventLog: int,
    Type: int,
    Category: int,
    EventID: int,
    UserSid: _win32typing.PySID | None,
    Strings: Iterable[str] | None,
    RawData: bytes | None,
    /,
) -> None: ...
def EvtOpenChannelEnum(Session: _win32typing.PyEVT_HANDLE | None = ..., Flags: int = ...) -> _win32typing.PyEVT_HANDLE: ...
def EvtFormatMessage(Metadata, Event, Flags, ResourceId=...): ...
def EvtNextChannelPath(ChannelEnum: _win32typing.PyEVT_HANDLE): ...
def EvtOpenLog(Path, Flags, Session: _win32typing.PyEVT_HANDLE | None = ...) -> _win32typing.PyEVT_HANDLE: ...
def EvtClearLog(
    ChannelPath, TargetFilePath: Incomplete | None = ..., Session: _win32typing.PyEVT_HANDLE | None = ..., Flags: int = ...
) -> None: ...
def EvtExportLog(
    Path, TargetFilePath, Flags, Query: Incomplete | None = ..., Session: _win32typing.PyEVT_HANDLE | None = ...
) -> None: ...
def EvtArchiveExportedLog(LogFilePath, Locale, Session: _win32typing.PyEVT_HANDLE | None = ..., Flags=...) -> None: ...
def EvtGetExtendedStatus(): ...
def EvtQuery(
    Path: str, Flags: int, Query: str | None = ..., Session: _win32typing.PyEVT_HANDLE | None = ...
) -> _win32typing.PyEVT_HANDLE: ...
def EvtNext(
    ResultSet: _win32typing.PyEVT_HANDLE, Count: int, Timeout: int = ..., Flags: int = ...
) -> tuple[_win32typing.PyEVT_HANDLE, ...]: ...
def EvtSeek(
    ResultSet: _win32typing.PyEVT_HANDLE, Position, Flags, Bookmark: _win32typing.PyEVT_HANDLE | None = ..., Timeout: int = ...
) -> None: ...
def EvtCreateRenderContext(Flags): ...
def EvtRender(Event: _win32typing.PyEVT_HANDLE, Flags: int, Context=...): ...
def EvtSubscribe(
    ChannelPath,
    Flags,
    SignalEvent: Incomplete | None = ...,
    Callback: Incomplete | None = ...,
    Context: Incomplete | None = ...,
    Query: Incomplete | None = ...,
    Session: _win32typing.PyEVT_HANDLE | None = ...,
    Bookmark: _win32typing.PyEVT_HANDLE | None = ...,
) -> _win32typing.PyEVT_HANDLE: ...
def EvtCreateBookmark(BookmarkXML: Incomplete | None = ...) -> _win32typing.PyEVT_HANDLE: ...
def EvtUpdateBookmark(Bookmark: _win32typing.PyEVT_HANDLE, Event: _win32typing.PyEVT_HANDLE) -> _win32typing.PyEVT_HANDLE: ...
def EvtGetChannelConfigProperty(
    ChannelConfig: _win32typing.PyEVT_HANDLE, PropertyId, Flags=...
) -> tuple[Incomplete, Incomplete]: ...
def EvtOpenChannelConfig(
    ChannelPath, Session: _win32typing.PyEVT_HANDLE | None = ..., Flags=...
) -> _win32typing.PyEVT_HANDLE: ...
def EvtOpenSession(
    Login: _win32typing.PyEVT_RPC_LOGIN, LoginClass, Timeout: int = ..., Flags=...
) -> _win32typing.PyEVT_HANDLE: ...
def EvtOpenPublisherEnum(Session: _win32typing.PyEVT_HANDLE | None = ..., Flags: int = ...) -> _win32typing.PyEVT_HANDLE: ...
def EvtNextPublisherId(PublisherEnum: _win32typing.PyEVT_HANDLE): ...
def EvtOpenPublisherMetadata(
    PublisherIdentity: str,
    Session: _win32typing.PyEVT_HANDLE | None = ...,
    LogFilePath: Incomplete | None = ...,
    Locale: int = ...,
    Flags: int = ...,
) -> _win32typing.PyEVT_HANDLE: ...
def EvtGetPublisherMetadataProperty(
    PublisherMetadata: _win32typing.PyEVT_HANDLE, PropertyId, Flags=...
) -> tuple[Incomplete, Incomplete]: ...
def EvtOpenEventMetadataEnum(PublisherMetadata: _win32typing.PyEVT_HANDLE, Flags=...) -> _win32typing.PyEVT_HANDLE: ...
def EvtNextEventMetadata(EventMetadataEnum: _win32typing.PyEVT_HANDLE, Flags=...) -> _win32typing.PyEVT_HANDLE: ...
def EvtGetEventMetadataProperty(
    EventMetadata: _win32typing.PyEVT_HANDLE, PropertyId, Flags=...
) -> tuple[Incomplete, Incomplete]: ...
def EvtGetLogInfo(Log: _win32typing.PyEVT_HANDLE, PropertyId) -> tuple[Incomplete, Incomplete]: ...
def EvtGetEventInfo(Event: _win32typing.PyEVT_HANDLE, PropertyId) -> tuple[Incomplete, Incomplete]: ...
def EvtGetObjectArraySize(ObjectArray: _win32typing.PyEVT_HANDLE): ...
def EvtGetObjectArrayProperty(
    ObjectArray: _win32typing.PyEVT_HANDLE, PropertyId, ArrayIndex, Flags=...
) -> tuple[Incomplete, Incomplete]: ...

EVENTLOG_FORWARDS_READ: Final = 0x0004
EVENTLOG_BACKWARDS_READ: Final = 0x0008
EVENTLOG_SEEK_READ: Final = 0x0002
EVENTLOG_SEQUENTIAL_READ: Final = 0x0001
EVENTLOG_SUCCESS: Final = 0x0000
EVENTLOG_ERROR_TYPE: Final = 0x0001
EVENTLOG_WARNING_TYPE: Final = 0x0002
EVENTLOG_INFORMATION_TYPE: Final = 0x0004
EVENTLOG_AUDIT_SUCCESS: Final = 0x0008
EVENTLOG_AUDIT_FAILURE: Final = 0x0010
EVENTLOG_START_PAIRED_EVENT: Final = 0x0001
EVENTLOG_END_PAIRED_EVENT: Final = 0x0002
EVENTLOG_END_ALL_PAIRED_EVENTS: Final = 0x0004
EVENTLOG_PAIRED_EVENT_ACTIVE: Final = 0x0008
EVENTLOG_PAIRED_EVENT_INACTIVE: Final = 0x0010
EvtOpenChannelPath: Final = 0x1
EvtOpenFilePath: Final = 0x2
EvtExportLogChannelPath: Final = 0x1
EvtExportLogFilePath: Final = 0x2
EvtExportLogTolerateQueryErrors: Final = 0x1000
EvtFormatMessageEvent: Final = 1
EvtFormatMessageLevel: Final = 2
EvtFormatMessageTask: Final = 3
EvtFormatMessageOpcode: Final = 4
EvtFormatMessageKeyword: Final = 5
EvtFormatMessageChannel: Final = 6
EvtFormatMessageProvider: Final = 7
EvtFormatMessageId: Final = 8
EvtFormatMessageXml: Final = 9
EvtSystemProviderName: Final = 0
EvtSystemProviderGuid: Final = 1
EvtSystemEventID: Final = 2
EvtSystemQualifiers: Final = 3
EvtSystemLevel: Final = 4
EvtSystemTask: Final = 5
EvtSystemOpcode: Final = 6
EvtSystemKeywords: Final = 7
EvtSystemTimeCreated: Final = 8
EvtSystemEventRecordId: Final = 9
EvtSystemActivityID: Final = 10
EvtSystemRelatedActivityID: Final = 11
EvtSystemProcessID: Final = 12
EvtSystemThreadID: Final = 13
EvtSystemChannel: Final = 14
EvtSystemComputer: Final = 15
EvtSystemUserID: Final = 16
EvtSystemVersion: Final = 17
EvtSystemPropertyIdEND: Final = 18
EvtQueryChannelPath: Final = 0x1
EvtQueryFilePath: Final = 0x2
EvtQueryForwardDirection: Final = 0x100
EvtQueryReverseDirection: Final = 0x200
EvtQueryTolerateQueryErrors: Final = 0x1000
EvtSeekRelativeToFirst: Final = 1
EvtSeekRelativeToLast: Final = 2
EvtSeekRelativeToCurrent: Final = 3
EvtSeekRelativeToBookmark: Final = 4
EvtSeekOriginMask: Final = 7
EvtSeekStrict: Final = 0x10000
EvtRenderEventValues: Final = 0
EvtRenderEventXml: Final = 1
EvtRenderBookmark: Final = 2
EvtRenderContextValues: Final = 0
EvtRenderContextSystem: Final = 1
EvtRenderContextUser: Final = 2
EvtSubscribeToFutureEvents: Final = 1
EvtSubscribeStartAtOldestRecord: Final = 2
EvtSubscribeStartAfterBookmark: Final = 3
EvtSubscribeOriginMask: Final = 3
EvtSubscribeTolerateQueryErrors: Final = 0x1000
EvtSubscribeStrict: Final = 0x10000
EvtSubscribeActionError: Final = 0
EvtSubscribeActionDeliver: Final = 1
EvtVarTypeNull: Final = 0
EvtVarTypeString: Final = 1
EvtVarTypeAnsiString: Final = 2
EvtVarTypeSByte: Final = 3
EvtVarTypeByte: Final = 4
EvtVarTypeInt16: Final = 5
EvtVarTypeUInt16: Final = 6
EvtVarTypeInt32: Final = 7
EvtVarTypeUInt32: Final = 8
EvtVarTypeInt64: Final = 9
EvtVarTypeUInt64: Final = 10
EvtVarTypeSingle: Final = 11
EvtVarTypeDouble: Final = 12
EvtVarTypeBoolean: Final = 13
EvtVarTypeBinary: Final = 14
EvtVarTypeGuid: Final = 15
EvtVarTypeSizeT: Final = 16
EvtVarTypeFileTime: Final = 17
EvtVarTypeSysTime: Final = 18
EvtVarTypeSid: Final = 19
EvtVarTypeHexInt32: Final = 20
EvtVarTypeHexInt64: Final = 21
EvtVarTypeEvtHandle: Final = 32
EvtVarTypeEvtXml: Final = 35
EvtChannelConfigEnabled: Final = 0
EvtChannelConfigIsolation: Final = 1
EvtChannelConfigType: Final = 2
EvtChannelConfigOwningPublisher: Final = 3
EvtChannelConfigClassicEventlog: Final = 4
EvtChannelConfigAccess: Final = 5
EvtChannelLoggingConfigRetention: Final = 6
EvtChannelLoggingConfigAutoBackup: Final = 7
EvtChannelLoggingConfigMaxSize: Final = 8
EvtChannelLoggingConfigLogFilePath: Final = 9
EvtChannelPublishingConfigLevel: Final = 10
EvtChannelPublishingConfigKeywords: Final = 11
EvtChannelPublishingConfigControlGuid: Final = 12
EvtChannelPublishingConfigBufferSize: Final = 13
EvtChannelPublishingConfigMinBuffers: Final = 14
EvtChannelPublishingConfigMaxBuffers: Final = 15
EvtChannelPublishingConfigLatency: Final = 16
EvtChannelPublishingConfigClockType: Final = 17
EvtChannelPublishingConfigSidType: Final = 18
EvtChannelPublisherList: Final = 19
EvtChannelConfigPropertyIdEND: Final = 21
EvtRpcLogin: Final[int]
EvtRpcLoginAuthDefault: Final = 0
EvtRpcLoginAuthNegotiate: Final = 1
EvtRpcLoginAuthKerberos: Final = 2
EvtRpcLoginAuthNTLM: Final = 3
EvtPublisherMetadataPublisherGuid: Final = 0
EvtPublisherMetadataResourceFilePath: Final = 1
EvtPublisherMetadataParameterFilePath: Final = 2
EvtPublisherMetadataMessageFilePath: Final = 3
EvtPublisherMetadataHelpLink: Final = 4
EvtPublisherMetadataPublisherMessageID: Final = 5
EvtPublisherMetadataChannelReferences: Final = 6
EvtPublisherMetadataChannelReferencePath: Final = 7
EvtPublisherMetadataChannelReferenceIndex: Final = 8
EvtPublisherMetadataChannelReferenceID: Final = 9
EvtPublisherMetadataChannelReferenceFlags: Final = 10
EvtPublisherMetadataChannelReferenceMessageID: Final = 11
EvtPublisherMetadataLevels: Final = 12
EvtPublisherMetadataLevelName: Final = 13
EvtPublisherMetadataLevelValue: Final = 14
EvtPublisherMetadataLevelMessageID: Final = 15
EvtPublisherMetadataTasks: Final = 16
EvtPublisherMetadataTaskName: Final = 17
EvtPublisherMetadataTaskEventGuid: Final = 18
EvtPublisherMetadataTaskValue: Final = 19
EvtPublisherMetadataTaskMessageID: Final = 20
EvtPublisherMetadataOpcodes: Final = 21
EvtPublisherMetadataOpcodeName: Final = 22
EvtPublisherMetadataOpcodeValue: Final = 23
EvtPublisherMetadataOpcodeMessageID: Final = 24
EvtPublisherMetadataKeywords: Final = 25
EvtPublisherMetadataKeywordName: Final = 26
EvtPublisherMetadataKeywordValue: Final = 27
EvtPublisherMetadataKeywordMessageID: Final = 28
EvtPublisherMetadataPropertyIdEND: Final = 29
EventMetadataEventID: Final = 0
EventMetadataEventVersion: Final = 1
EventMetadataEventChannel: Final = 2
EventMetadataEventLevel: Final = 3
EventMetadataEventOpcode: Final = 4
EventMetadataEventTask: Final = 5
EventMetadataEventKeyword: Final = 6
EventMetadataEventMessageID: Final = 7
EventMetadataEventTemplate: Final = 8
EvtEventMetadataPropertyIdEND: Final = 9
EvtLogCreationTime: Final = 0
EvtLogLastAccessTime: Final = 1
EvtLogLastWriteTime: Final = 2
EvtLogFileSize: Final = 3
EvtLogAttributes: Final = 4
EvtLogNumberOfLogRecords: Final = 5
EvtLogOldestRecordNumber: Final = 6
EvtLogFull: Final = 7
EvtEventQueryIDs: Final = 0
EvtEventPath: Final = 1
EvtEventPropertyIdEND: Final = 2
UNICODE: Final = 1
