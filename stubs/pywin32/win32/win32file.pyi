from _typeshed import Incomplete, ReadableBuffer, WriteableBuffer
from socket import socket
from typing import Final, TypeVar, overload
from typing_extensions import deprecated

import _win32typing
from win32.lib.pywintypes import TimeType, error as error

_BufferT = TypeVar("_BufferT", bound=_win32typing.PyOVERLAPPEDReadBuffer | WriteableBuffer)

def AreFileApisANSI(): ...
def CancelIo(handle: int, /) -> None: ...
def CopyFile(_from: str, to: str, bFailIfExists, /) -> None: ...
def CopyFileW(_from: str, to: str, bFailIfExists, /) -> None: ...
def CreateDirectory(name: str, sa: _win32typing.PySECURITY_ATTRIBUTES, /) -> None: ...
def CreateDirectoryW(name: str, sa: _win32typing.PySECURITY_ATTRIBUTES, /) -> None: ...
def CreateDirectoryEx(templateName: str, newDirectory: str, sa: _win32typing.PySECURITY_ATTRIBUTES, /) -> None: ...
def CreateFile(
    fileName: str,
    desiredAccess: int,
    shareMode: int,
    attributes: _win32typing.PySECURITY_ATTRIBUTES | None,
    CreationDisposition: int,
    flagsAndAttributes: int,
    hTemplateFile: int | None,
    /,
) -> _win32typing.PyHANDLE: ...
def CreateIoCompletionPort(handle: int, existing: int, completionKey, numThreads, /) -> int: ...
def CreateMailslot(Name, MaxMessageSize, ReadTimeout, SecurityAttributes: _win32typing.PySECURITY_ATTRIBUTES, /) -> int: ...
def GetMailslotInfo(Mailslot: int, /) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete]: ...
def SetMailslotInfo(Mailslot: int, ReadTimeout, /) -> None: ...
def DefineDosDevice(flags, deviceName: str, targetPath: str, /) -> None: ...
def DefineDosDeviceW(flags, deviceName: str, targetPath: str, /) -> None: ...
def DeleteFile(fileName: str, /) -> None: ...

@overload
def DeviceIoControl(
    Device: int | _win32typing.PyHANDLE,
    IoControlCode: int,
    InBuffer: ReadableBuffer | None,
    OutBuffer: int,
    Overlapped: None = None,
) -> bytes: ...
@overload
def DeviceIoControl(
    Device: int | _win32typing.PyHANDLE,
    IoControlCode: int,
    InBuffer: ReadableBuffer | None,
    OutBuffer: int,
    Overlapped: _win32typing.PyOVERLAPPED,
) -> memoryview: ...
@overload
def DeviceIoControl(
    Device: int | _win32typing.PyHANDLE,
    IoControlCode: int,
    InBuffer: ReadableBuffer | None,
    OutBuffer: _BufferT,
    Overlapped: _win32typing.PyOVERLAPPED | None = None,
) -> _BufferT: ...

def FindClose(hFindFile, /) -> None: ...
def FindCloseChangeNotification(hChangeHandle, /) -> None: ...
def FindFirstChangeNotification(pathName: str, bWatchSubtree, notifyFilter, /): ...
def FindNextChangeNotification(hChangeHandle, /): ...
def FlushFileBuffers(hFile: int, /) -> None: ...
def GetBinaryType(appName: str, /) -> int: ...
def GetDiskFreeSpace(rootPathName: str, /) -> tuple[Incomplete, Incomplete, Incomplete, Incomplete]: ...
def GetDiskFreeSpaceEx(rootPathName: str, /) -> tuple[int, int, int]: ...
def GetDriveType(rootPathName: str, /): ...
def GetDriveTypeW(rootPathName: str, /): ...
def GetFileAttributes(fileName: str, /): ...
def GetFileAttributesW(fileName: str, /): ...
def GetFileTime(
    handle: int, creationTime: TimeType, accessTime: TimeType, writeTime: TimeType, /
) -> tuple[TimeType, TimeType, TimeType]: ...
def SetFileTime(
    File: int,
    CreationTime: TimeType | None = ...,
    LastAccessTime: TimeType | None = ...,
    LastWriteTime: TimeType | None = ...,
    UTCTimes: bool = ...,
) -> None: ...
def GetFileInformationByHandle(handle: int, /): ...
def GetCompressedFileSize(): ...
def GetFileSize(): ...
def AllocateReadBuffer(bufSize: int, /) -> _win32typing.PyOVERLAPPEDReadBuffer: ...

@overload
def ReadFile(hFile: int, bufSize: int, overlapped: None = None, /) -> tuple[int, bytes]: ...
@overload
def ReadFile(
    hFile: int, bufSize: int, overlapped: _win32typing.PyOVERLAPPED, /
) -> tuple[int, _win32typing.PyOVERLAPPEDReadBuffer]: ...
@overload
def ReadFile(
    hFile: int, buffer: _win32typing.PyOVERLAPPEDReadBuffer | WriteableBuffer, overlapped: None = None, /
) -> tuple[int, bytes]: ...
@overload
def ReadFile(hFile: int, buffer: _BufferT, overlapped: _win32typing.PyOVERLAPPED, /) -> tuple[int, _BufferT]: ...

def WriteFile(
    hFile: int, data: str | bytes | _win32typing.PyOVERLAPPEDReadBuffer, ol: _win32typing.PyOVERLAPPED | None = ..., /
) -> tuple[int, int]: ...
def CloseHandle(handle: int, /) -> None: ...
def LockFileEx(hFile: int, _int, _int1, _int2, ol: _win32typing.PyOVERLAPPED | None = ..., /) -> None: ...
def UnlockFileEx(hFile: int, _int, _int1, ol: _win32typing.PyOVERLAPPED | None = ..., /) -> None: ...
def GetQueuedCompletionStatus(hPort: int, timeOut, /) -> tuple[Incomplete, Incomplete, Incomplete, _win32typing.PyOVERLAPPED]: ...
def PostQueuedCompletionStatus(
    handle: int, numberOfbytes: int = ..., completionKey: int = ..., overlapped: _win32typing.PyOVERLAPPED | None = ..., /
): ...
def GetFileType(hFile: int, /): ...
def GetLogicalDrives(): ...
def GetOverlappedResult(hFile: int, overlapped: _win32typing.PyOVERLAPPED, bWait: int | bool, /) -> int: ...
def LockFile(hFile: int, offsetLow, offsetHigh, nNumberOfBytesToLockLow, nNumberOfBytesToLockHigh, /) -> None: ...
def MoveFile(existingFileName: str, newFileName: str, /) -> None: ...
def MoveFileW(existingFileName: str, newFileName: str, /) -> None: ...
def MoveFileEx(existingFileName: str, newFileName: str, flags, /) -> None: ...
def MoveFileExW(existingFileName: str, newFileName: str, flags, /) -> None: ...
def QueryDosDevice(DeviceName: str, /) -> str: ...
def ReadDirectoryChangesW(
    handle: int, size, bWatchSubtree, dwNotifyFilter, overlapped: _win32typing.PyOVERLAPPED | None = ..., /
) -> None: ...
def FILE_NOTIFY_INFORMATION(buffer: str, size, /) -> tuple[tuple[Incomplete, Incomplete], ...]: ...
def SetCurrentDirectory(lpPathName: str, /) -> None: ...
def SetEndOfFile(hFile: int, /) -> None: ...
def SetFileApisToANSI() -> None: ...
def SetFileApisToOEM() -> None: ...
def SetFileAttributes(filename: str, newAttributes: int, /) -> None: ...

@overload
@deprecated("Support for passing two ints to create a 64-bit value is deprecated; pass a single int instead")
def SetFilePointer(handle: int, offset: tuple[int, int], moveMethod, /) -> None: ...
@overload
def SetFilePointer(handle: int, offset: int, moveMethod, /) -> None: ...

def SetVolumeLabel(rootPathName: str, volumeName: str, /) -> None: ...
def UnlockFile(hFile: int, offsetLow, offsetHigh, nNumberOfBytesToUnlockLow, nNumberOfBytesToUnlockHigh, /) -> None: ...
def TransmitFile(
    Socket,
    File: int,
    NumberOfBytesToWrite,
    NumberOfBytesPerSend,
    Overlapped: _win32typing.PyOVERLAPPED,
    Flags,
    Head: Incomplete | None = ...,
    Tail: Incomplete | None = ...,
) -> None: ...
def ConnectEx(
    s, name, Overlapped: _win32typing.PyOVERLAPPED, SendBuffer: Incomplete | None = ...
) -> tuple[Incomplete, Incomplete]: ...
def AcceptEx(slistening, sAccepting, buffer, ol: _win32typing.PyOVERLAPPED, /) -> None: ...
def CalculateSocketEndPointSize(socket, /): ...
def GetAcceptExSockaddrs(
    sAccepting, buffer: _win32typing.PyOVERLAPPEDReadBuffer, /
) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def WSAEventSelect(socket: socket, hEvent: int, networkEvents: int, /) -> None: ...
def WSAEnumNetworkEvents(s: socket, hEvent: int, /) -> dict[int, int]: ...
def WSAAsyncSelect(socket, hwnd: int, _int, networkEvents, /) -> None: ...
def WSASend(s, buffer: str, ol: _win32typing.PyOVERLAPPED, dwFlags, /) -> tuple[Incomplete, Incomplete]: ...
def WSARecv(s, buffer, ol: _win32typing.PyOVERLAPPED, dwFlags, /) -> tuple[Incomplete, Incomplete]: ...
def BuildCommDCB(_def: str, dcb: _win32typing.PyDCB, /) -> _win32typing.PyDCB: ...
def ClearCommError(handle: int, /) -> tuple[Incomplete, _win32typing.PyCOMSTAT]: ...
def EscapeCommFunction(handle: int, /) -> None: ...
def GetCommState(handle: int, /) -> _win32typing.PyDCB: ...
def SetCommState(handle: int, dcb: _win32typing.PyDCB, /) -> None: ...
def ClearCommBreak(handle: int, /) -> None: ...
def GetCommMask(handle: int, /): ...
def SetCommMask(handle: int, val, /): ...
def GetCommModemStatus(handle: int, /): ...
def GetCommTimeouts(handle: int, /): ...
def SetCommTimeouts(handle: int, val, /): ...
def PurgeComm(handle: int, action, /) -> None: ...
def SetCommBreak(handle: int, /) -> None: ...
def SetupComm(handle: int, dwInQueue, dwOutQueue, /) -> None: ...
def TransmitCommChar(handle: int, cChar, /) -> None: ...
def WaitCommEvent(handle: int, overlapped: _win32typing.PyOVERLAPPED, /) -> tuple[int, int]: ...
def SetVolumeMountPoint(VolumeMountPoint: str, VolumeName: str) -> str: ...
def DeleteVolumeMountPoint(VolumeMountPoint: str) -> None: ...
def GetVolumeNameForVolumeMountPoint(VolumeMountPoint: str) -> str: ...
def GetVolumePathName(FileName: str, BufferLength: int = ...) -> str: ...
def GetVolumePathNamesForVolumeName(VolumeName: str) -> list[Incomplete]: ...
def CreateHardLink(
    FileName: str,
    ExistingFileName: str,
    SecurityAttributes: _win32typing.PySECURITY_ATTRIBUTES | None = ...,
    Transaction: int | None = ...,
) -> None: ...
def CreateSymbolicLink(SymlinkFileName: str, TargetFileName: str, Flags: int = ..., Transaction: int | None = ...) -> None: ...
def EncryptFile(filename: str, /) -> None: ...
def DecryptFile(filename: str, /) -> None: ...
def EncryptionDisable(DirName: str, Disable, /) -> None: ...
def FileEncryptionStatus(FileName: str, /): ...
def QueryUsersOnEncryptedFile(FileName: str, /) -> tuple[_win32typing.PySID, str, Incomplete]: ...
def QueryRecoveryAgentsOnEncryptedFile(FileName: str, /) -> tuple[_win32typing.PySID, str, Incomplete]: ...
def RemoveUsersFromEncryptedFile(FileName: str, pHashes: tuple[tuple[_win32typing.PySID, str, Incomplete], ...], /) -> None: ...
def AddUsersToEncryptedFile(FileName: str, pUsers: tuple[tuple[_win32typing.PySID, str, Incomplete], ...], /) -> None: ...
def DuplicateEncryptionInfoFile(
    SrcFileName: str,
    DstFileName: str,
    CreationDisposition,
    Attributes,
    SecurityAttributes: _win32typing.PySECURITY_ATTRIBUTES | None = ...,
) -> None: ...
def BackupRead(
    hFile: int, NumberOfBytesToRead, Buffer, bAbort, bProcessSecurity, lpContext, /
) -> tuple[Incomplete, Incomplete, Incomplete]: ...

@overload
@deprecated("Support for passing two ints to create a 64-bit value is deprecated; pass a single int instead")
def BackupSeek(hFile: int, NumberOfBytesToSeek: tuple[int, int], lpContext, /): ...
@overload
def BackupSeek(hFile: int, NumberOfBytesToSeek: int, lpContext, /): ...

def BackupWrite(
    hFile: int, NumberOfBytesToWrite, Buffer: str, bAbort, bProcessSecurity, lpContext, /
) -> tuple[Incomplete, Incomplete]: ...
def SetFileShortName(hFile: int, ShortName, /) -> None: ...
def CopyFileEx(
    ExistingFileName,
    NewFileName,
    ProgressRoutine: _win32typing.CopyProgressRoutine | None = ...,
    Data: Incomplete | None = ...,
    Cancel: bool = ...,
    CopyFlags: int = ...,
    Transaction: int | None = ...,
) -> None: ...
def MoveFileWithProgress(
    ExistingFileName,
    NewFileName,
    ProgressRoutine: _win32typing.CopyProgressRoutine | None = ...,
    Data: Incomplete | None = ...,
    Flags: int = ...,
    Transaction: int | None = ...,
) -> None: ...
def ReplaceFile(
    ReplacedFileName,
    ReplacementFileName,
    BackupFileName: Incomplete | None = ...,
    ReplaceFlags: int = ...,
    Exclude: Incomplete | None = ...,
    Reserved: Incomplete | None = ...,
    /,
) -> None: ...
def OpenEncryptedFileRaw(FileName, Flags, /): ...
def ReadEncryptedFileRaw(ExportCallback, CallbackContext, Context, /) -> None: ...
def WriteEncryptedFileRaw(ImportCallback, CallbackContext, Context, /) -> None: ...
def CloseEncryptedFileRaw(Context, /) -> None: ...
def CreateFileW(
    FileName: str,
    DesiredAccess,
    ShareMode,
    SecurityAttributes: _win32typing.PySECURITY_ATTRIBUTES,
    CreationDisposition,
    FlagsAndAttributes,
    TemplateFile: int | None = ...,
    Transaction: int | None = ...,
    MiniVersion: Incomplete | None = ...,
    ExtendedParameter: Incomplete | None = ...,
) -> int: ...
def DeleteFileW(FileName: str, Transaction: int | None = ...) -> None: ...
def GetFileAttributesEx(FileName: str, InfoLevelId=..., Transaction: int | None = ...): ...
def SetFileAttributesW(FileName, FileAttributes, Transaction: int | None = ...) -> None: ...
def CreateDirectoryExW(
    TemplateDirectory: str,
    NewDirectory: str,
    SecurityAttributes: _win32typing.PySECURITY_ATTRIBUTES | None = ...,
    Transaction: int | None = ...,
) -> None: ...
def RemoveDirectory(PathName: str, Transaction: int | None = ...) -> None: ...
def FindFilesW(
    FileName: str, Transaction: int | None = ...
) -> list[tuple[int, Incomplete, Incomplete, Incomplete, int, int, int, int, str, str]]: ...
def FindFilesIterator(FileName: str, Transaction: int | None = ...): ...
def FindStreams(FileName: str, Transaction: int | None = ...) -> list[tuple[Incomplete, str]]: ...
def FindFileNames(FileName: str, Transaction: int | None = ...) -> list[str]: ...
def GetFinalPathNameByHandle(File: int, Flags) -> str: ...
def SfcGetNextProtectedFile() -> list[Incomplete]: ...
def SfcIsFileProtected(ProtFileName: str, /): ...
def GetLongPathName(ShortPath: str, Transaction: int | None = ...) -> str: ...
def GetFullPathName(FileName, Transaction: int | None = ...): ...
def Wow64DisableWow64FsRedirection(): ...
def Wow64RevertWow64FsRedirection(OldValue, /) -> None: ...
def GetFileInformationByHandleEx(File: int, FileInformationClass): ...

@overload
@deprecated("Support for passing two ints to create a 64-bit value is deprecated; pass a single int instead")
def SetFileInformationByHandle(File: int, FileInformationClass, Information: tuple[int, int]) -> None: ...
@overload
def SetFileInformationByHandle(File: int, FileInformationClass, Information) -> None: ...

def ReOpenFile(OriginalFile: int, DesiredAccess, ShareMode, Flags) -> int: ...

@overload
@deprecated("Support for passing two ints to create a 64-bit value is deprecated; pass a single int instead")
def OpenFileById(
    File: int,
    FileId: tuple[int, int],
    DesiredAccess,
    ShareMode,
    Flags,
    SecurityAttributes: _win32typing.PySECURITY_ATTRIBUTES | None = ...,
) -> int: ...
@overload
def OpenFileById(
    File: int,
    FileId: _win32typing.PyIID | int,
    DesiredAccess,
    ShareMode,
    Flags,
    SecurityAttributes: _win32typing.PySECURITY_ATTRIBUTES | None = ...,
) -> int: ...

def DCB() -> _win32typing.PyDCB: ...
def GetFileAttributesExW(FileName: str, InfoLevelId: int = ..., Transaction: int | None = None): ...
def OVERLAPPED() -> _win32typing.PyOVERLAPPED: ...

FILE_GENERIC_READ: Final[int]
FILE_GENERIC_WRITE: Final[int]
FILE_ALL_ACCESS: Final[int]
GENERIC_READ: Final = 0x80000000
GENERIC_WRITE: Final = 0x40000000
GENERIC_EXECUTE: Final = 0x20000000
FILE_SHARE_DELETE: Final = 0x00000004
FILE_SHARE_READ: Final = 0x00000001
FILE_SHARE_WRITE: Final = 0x00000002
CREATE_NEW: Final = 1
CREATE_ALWAYS: Final = 2
OPEN_EXISTING: Final = 3
OPEN_ALWAYS: Final = 4
TRUNCATE_EXISTING: Final = 5
FILE_ATTRIBUTE_ARCHIVE: Final = 0x20
FILE_ATTRIBUTE_DIRECTORY: Final = 0x00000010
FILE_ATTRIBUTE_COMPRESSED: Final = 0x00000800
FILE_ATTRIBUTE_HIDDEN: Final = 0x00000002
FILE_ATTRIBUTE_NORMAL: Final = 0x00000080
FILE_ATTRIBUTE_OFFLINE: Final = 0x00001000
FILE_ATTRIBUTE_READONLY: Final = 0x00000001
FILE_ATTRIBUTE_SYSTEM: Final = 0x00000004
FILE_ATTRIBUTE_TEMPORARY: Final = 0x00000100
FILE_FLAG_WRITE_THROUGH: Final = 0x80000000
FILE_FLAG_OVERLAPPED: Final = 0x40000000
FILE_FLAG_NO_BUFFERING: Final = 0x20000000
FILE_FLAG_RANDOM_ACCESS: Final = 0x10000000
FILE_FLAG_SEQUENTIAL_SCAN: Final = 0x08000000
FILE_FLAG_DELETE_ON_CLOSE: Final = 0x04000000
FILE_FLAG_BACKUP_SEMANTICS: Final = 0x02000000
FILE_FLAG_POSIX_SEMANTICS: Final = 0x01000000
FILE_FLAG_OPEN_REPARSE_POINT: Final = 0x00200000
SECURITY_ANONYMOUS: Final = 0x00000007
SECURITY_IDENTIFICATION: Final[int]
SECURITY_IMPERSONATION: Final[int]
SECURITY_DELEGATION: Final[int]
SECURITY_CONTEXT_TRACKING: Final = 0x00040000
SECURITY_EFFECTIVE_ONLY: Final = 0x00080000
SCS_32BIT_BINARY: Final = 0
SCS_DOS_BINARY: Final = 1
SCS_OS216_BINARY: Final = 5
SCS_PIF_BINARY: Final = 3
SCS_POSIX_BINARY: Final = 4
SCS_WOW_BINARY: Final = 2
DRIVE_UNKNOWN: Final = 0
DRIVE_NO_ROOT_DIR: Final = 1
DRIVE_REMOVABLE: Final = 2
DRIVE_FIXED: Final = 3
DRIVE_REMOTE: Final = 4
DRIVE_CDROM: Final = 5
DRIVE_RAMDISK: Final = 6
FILE_TYPE_UNKNOWN: Final = 0x0000
FILE_TYPE_DISK: Final = 0x0001
FILE_TYPE_CHAR: Final = 0x0002
FILE_TYPE_PIPE: Final = 0x0003
MOVEFILE_COPY_ALLOWED: Final = 0x2
MOVEFILE_DELAY_UNTIL_REBOOT: Final = 0x4
MOVEFILE_REPLACE_EXISTING: Final = 0x1
MOVEFILE_WRITE_THROUGH: Final = 0x8
MOVEFILE_CREATE_HARDLINK: Final = 0x10
MOVEFILE_FAIL_IF_NOT_TRACKABLE: Final = 0x20
FILE_BEGIN: Final = 0
FILE_END: Final = 2
FILE_CURRENT: Final = 1
SO_UPDATE_ACCEPT_CONTEXT: Final = 0x700
SO_UPDATE_CONNECT_CONTEXT: Final = 0x7010
SO_CONNECT_TIME: Final = 0x700
WSAEWOULDBLOCK: Final = 10035
WSAENETDOWN: Final = 10050
WSAENOTCONN: Final = 10057
WSAEINTR: Final = 10004
WSAEINPROGRESS: Final = 10036
WSAENETRESET: Final = 10052
WSAENOTSOCK: Final = 10038
WSAEFAULT: Final = 10014
WSAEOPNOTSUPP: Final = 10045
WSAESHUTDOWN: Final = 10058
WSAEMSGSIZE: Final = 10040
WSAEINVAL: Final = 10022
WSAECONNABORTED: Final = 10053
WSAECONNRESET: Final = 10054
WSAENOBUFS: Final = 10055
WSAEDISCON: Final = 10101
WSA_IO_PENDING: Final = 997
WSA_OPERATION_ABORTED: Final = 995
FD_READ: Final[int]
FD_WRITE: Final[int]
FD_OOB: Final[int]
FD_ACCEPT: Final[int]
FD_CONNECT: Final[int]
FD_CLOSE: Final[int]
FD_QOS: Final[int]
FD_GROUP_QOS: Final[int]
FD_ROUTING_INTERFACE_CHANGE: Final[int]
FD_ADDRESS_LIST_CHANGE: Final[int]
EV_BREAK: Final = 0x0040
EV_CTS: Final = 0x0008
EV_DSR: Final = 0x0010
EV_ERR: Final = 0x0080
EV_RING: Final = 0x0100
EV_RLSD: Final = 0x0020
EV_RXCHAR: Final = 0x0001
EV_RXFLAG: Final = 0x0002
EV_TXEMPTY: Final = 0x0004
CBR_110: Final = 110
CBR_19200: Final = 19200
CBR_300: Final = 300
CBR_38400: Final = 38400
CBR_600: Final = 600
CBR_56000: Final = 56000
CBR_1200: Final = 1200
CBR_57600: Final = 57600
CBR_2400: Final = 2400
CBR_115200: Final = 11520
CBR_4800: Final = 4800
CBR_128000: Final = 128000
CBR_9600: Final = 9600
CBR_256000: Final = 256000
CBR_14400: Final = 14400
DTR_CONTROL_DISABLE: Final = 0x00
DTR_CONTROL_ENABLE: Final = 0x01
DTR_CONTROL_HANDSHAKE: Final = 0x02
RTS_CONTROL_DISABLE: Final = 0x00
RTS_CONTROL_ENABLE: Final = 0x01
RTS_CONTROL_HANDSHAKE: Final = 0x02
RTS_CONTROL_TOGGLE: Final = 0x03
EVENPARITY: Final = 2
MARKPARITY: Final = 3
NOPARITY: Final = 0
ODDPARITY: Final = 1
SPACEPARITY: Final = 4
ONESTOPBIT: Final = 0
ONE5STOPBITS: Final = 1
TWOSTOPBITS: Final = 2
CLRDTR: Final = 6
CLRRTS: Final = 4
SETDTR: Final = 5
SETRTS: Final = 3
SETXOFF: Final = 1
SETXON: Final = 2
SETBREAK: Final = 8
CLRBREAK: Final = 9
PURGE_TXABORT: Final = 0x0001
PURGE_RXABORT: Final = 0x0002
PURGE_TXCLEAR: Final = 0x0004
PURGE_RXCLEAR: Final = 0x0008
FILE_ENCRYPTABLE: Final = 0
FILE_IS_ENCRYPTED: Final = 1
FILE_SYSTEM_ATTR: Final = 2
FILE_ROOT_DIR: Final = 3
FILE_SYSTEM_DIR: Final = 4
FILE_UNKNOWN: Final = 5
FILE_SYSTEM_NOT_SUPPORT: Final = 6
FILE_USER_DISALLOWED: Final = 7
FILE_READ_ONLY: Final = 8
TF_DISCONNECT: Final = 0x01
TF_REUSE_SOCKET: Final = 0x02
TF_WRITE_BEHIND: Final = 0x04
TF_USE_DEFAULT_WORKER: Final = 0x00
TF_USE_SYSTEM_THREAD: Final = 0x10
TF_USE_KERNEL_APC: Final = 0x20
COPY_FILE_ALLOW_DECRYPTED_DESTINATION: Final = 0x00000008
COPY_FILE_FAIL_IF_EXISTS: Final = 0x00000001
COPY_FILE_RESTARTABLE: Final = 0x00000002
COPY_FILE_OPEN_SOURCE_FOR_WRITE: Final = 0x00000004
COPY_FILE_COPY_SYMLINK: Final = 0x00000800
PROGRESS_CONTINUE: Final = 0
PROGRESS_CANCEL: Final = 1
PROGRESS_STOP: Final = 2
PROGRESS_QUIET: Final = 3
CALLBACK_CHUNK_FINISHED: Final = 0x00000000
CALLBACK_STREAM_SWITCH: Final = 0x00000001
REPLACEFILE_IGNORE_MERGE_ERRORS: Final = 0x00000002
REPLACEFILE_WRITE_THROUGH: Final = 0x00000001
CREATE_FOR_IMPORT: Final = 1
CREATE_FOR_DIR: Final = 2
OVERWRITE_HIDDEN: Final = 4
GetFileExInfoStandard: Final = 1
SYMBOLIC_LINK_FLAG_DIRECTORY: Final = 1
SYMBOLIC_LINK_FLAG_ALLOW_UNPRIVILEGED_CREATE: Final = 2
FileBasicInfo: Final = 0
FileStandardInfo: Final = 1
FileNameInfo: Final = 2
FileRenameInfo: Final = 3
FileDispositionInfo: Final = 4
FileAllocationInfo: Final = 5
FileEndOfFileInfo: Final = 6
FileStreamInfo: Final = 7
FileCompressionInfo: Final = 8
FileAttributeTagInfo: Final = 9
FileIdBothDirectoryInfo: Final = 10
FileIdBothDirectoryRestartInfo: Final = 11
FileIoPriorityHintInfo: Final = 12
IoPriorityHintVeryLow: Final = 0
IoPriorityHintLow: Final = 1
IoPriorityHintNormal: Final = 2
FileIdType: Final = 0
ObjectIdType: Final = 1
INVALID_HANDLE_VALUE: Final[int]
UNICODE: Final = 1

# win32pipe.FDCreatePipe is the only known public method to expose this. But it opens both read and write handles.
def _open_osfhandle(osfhandle: _win32typing.PyHANDLE, flags: int, /) -> int: ...
