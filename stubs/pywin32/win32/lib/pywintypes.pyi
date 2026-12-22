# Can't generate with stubgen because `import pywintypes` must be called first.
# Otherwise you get the error: "KeyError: 'pywintypes'"
from _typeshed import MaybeNone, ReadableBuffer
from collections.abc import Sequence
from datetime import datetime
from typing import ClassVar, Final, SupportsInt, TypedDict, final, overload, type_check_only
from typing_extensions import Never, NotRequired, Self, deprecated, disjoint_base

import _win32typing

@type_check_only
class PyTRUSTEE(TypedDict):
    TrusteeForm: int
    TrusteeType: int
    Identifier: SIDType | str
    # Accepted but ignored
    MultipleTrustee: NotRequired[None]
    MultipleTrusteeOperation: NotRequired[int]

@type_check_only
class PyEXPLICIT_ACCESS(TypedDict):
    AccessPermissions: int
    AccessMode: int
    Inheritance: int
    Trustee: PyTRUSTEE

class error(Exception):
    winerror: int
    funcname: str
    strerror: str
    def __init__(self, winerror: int, funcname: str, strerror: str, /) -> None: ...

class com_error(Exception): ...

class TimeType(datetime):  # aka: PyTime, PyDateTime
    __name__: ClassVar = "datetime"
    def Format(self, format: str = "%c") -> str: ...

@final
class IIDType:
    __name__: ClassVar = "PyIID"

@disjoint_base
class SECURITY_DESCRIPTORType:
    __name__: ClassVar = "PySECURITY_DESCRIPTOR"
    def Initialize(self) -> None: ...
    def GetSecurityDescriptorOwner(self) -> SIDType | MaybeNone: ...
    def GetSecurityDescriptorGroup(self) -> SIDType | MaybeNone: ...
    def GetSecurityDescriptorDacl(self) -> ACLType | MaybeNone: ...
    def GetSecurityDescriptorSacl(self) -> ACLType | MaybeNone: ...
    def GetSecurityDescriptorControl(self) -> tuple[int, int]: ...
    def SetSecurityDescriptorOwner(self, sid: SIDType | None, bOwnerDefaulted: bool, /) -> None: ...
    def SetSecurityDescriptorGroup(self, sid: SIDType | None, bOwnerDefaulted: bool, /) -> None: ...
    def SetDacl(self, bSaclPresent: bool, SACL: ACLType | None, bSaclDefaulted: bool, /) -> None: ...
    def SetSecurityDescriptorDacl(self, bSaclPresent: bool, SACL: ACLType | None, bSaclDefaulted: bool, /) -> None: ...
    def SetSecurityDescriptorSacl(self, bSaclPresent: bool, SACL: ACLType | None, bSaclDefaulted: bool, /) -> None: ...
    def SetSecurityDescriptorControl(self, ControlBitsOfInterest: int, ControlBitsToSet: int, /) -> None: ...
    def IsValid(self) -> bool: ...
    def GetLength(self) -> int: ...
    def IsSelfRelative(self) -> bool: ...

@final
class SECURITY_ATTRIBUTESType:
    __name__: ClassVar = "PySECURITY_ATTRIBUTES"
    bInheritHandle: int
    SECURITY_DESCRIPTOR: SECURITY_DESCRIPTORType

@disjoint_base
class SIDType:
    __name__: ClassVar = "PySID"
    def Initialize(self, idAuthority: _win32typing.SID_IDENTIFIER_AUTHORITY, numSubauthorities: int, /) -> None: ...
    def IsValid(self) -> bool: ...
    def SetSubAuthority(self, index: int, val: int, /) -> None: ...
    def GetLength(self) -> int: ...
    def GetSubAuthorityCount(self) -> int: ...
    def GetSubAuthority(self, index: int, /) -> int: ...
    def GetSidIdentifierAuthority(self) -> _win32typing.SID_IDENTIFIER_AUTHORITY: ...

@disjoint_base
class ACLType:
    __name__: ClassVar = "PyACL"
    def Initialize(self) -> None: ...
    def IsValid(self) -> bool: ...

    @overload
    @deprecated("""\
Early versions of this function supported only two arguments. \
This has been deprecated in preference of the three argument version, \
which reflects the win32 API and the new functions in this module.""")
    def AddAccessAllowedAce(self, access: int, sid: SIDType, /) -> None: ...
    @overload
    def AddAccessAllowedAce(self, revision: int, access: int, sid: SIDType, /) -> None: ...

    def AddAccessAllowedAceEx(self, revision: int, aceflags: int, access: int, sid: SIDType, /) -> None: ...
    def AddAccessAllowedObjectAce(
        self,
        AceRevision: int,
        AceFlags: int,
        AccessMask: int,
        ObjectTypeGuid: IIDType | None,
        InheritedObjectTypeGuid: IIDType | None,
        sid: SIDType,
        /,
    ) -> None: ...

    @overload
    @deprecated("""\
Early versions of this function supported only two arguments. \
This has been deprecated in preference of the three argument version, \
which reflects the win32 API and the new functions in this module.""")
    def AddAccessDeniedAce(self, access: int, sid: SIDType, /) -> None: ...
    @overload
    def AddAccessDeniedAce(self, revision: int, access: int, sid: SIDType, /) -> None: ...

    def AddAccessDeniedAceEx(self, revision: int, aceflags: int, access: int, sid: SIDType, /) -> None: ...
    def AddAccessDeniedObjectAce(
        self,
        AceRevision: int,
        AceFlags: int,
        AccessMask: int,
        ObjectTypeGuid: IIDType | None,
        InheritedObjectTypeGuid: IIDType | None,
        sid: SIDType,
        /,
    ) -> None: ...
    def AddMandatoryAce(self, AceRevision: int, AceFlags: int, MandatoryPolicy: int, LabelSid: SIDType, /) -> None: ...
    def AddAuditAccessAce(
        self, dwAceRevision: int, dwAccessMask: int, sid: SIDType, bAuditSuccess: bool, bAuditFailure: bool, /
    ) -> None: ...
    def AddAuditAccessAceEx(
        self, dwAceRevision: int, AceFlags: int, dwAccessMask: int, sid: SIDType, bAuditSuccess: bool, bAuditFailure: bool, /
    ) -> None: ...
    def AddAuditAccessObjectAce(
        self,
        dwAceRevision: int,
        AceFlags: int,
        dwAccessMask: int,
        ObjectTypeGuid: IIDType | None,
        InheritedObjectTypeGuid: IIDType | None,
        sid: SIDType,
        bAuditSuccess: bool,
        bAuditFailure: bool,
        /,
    ) -> None: ...
    def GetAclSize(self) -> int: ...
    def GetAclRevision(self) -> int: ...
    def GetAceCount(self) -> int: ...
    def GetAce(
        self, index: int, /
    ) -> (
        # ACCESS_ALLOWED, ACCESS_DENIED, SYSTEM_AUDIT, SYSTEM_MANDATORY_LABEL
        tuple[tuple[int, int], int, SIDType]
        # Object ACEs (ACCESS_ALLOWED_OBJECT, ACCESS_DENIED_OBJECT, SYSTEM_AUDIT_OBJECT), with ObjectType and InheritedObjectType
        | tuple[tuple[int, int], int, IIDType | None, IIDType | None, SIDType]
    ): ...
    def DeleteAce(self, index: int, /) -> None: ...
    def GetEffectiveRightsFromAcl(self, trustee: PyTRUSTEE, /) -> int: ...
    def GetAuditedPermissionsFromAcl(self, trustee: PyTRUSTEE, /) -> tuple[int, int]: ...
    def SetEntriesInAcl(self, obexpl_list: Sequence[PyEXPLICIT_ACCESS], /) -> None: ...
    def GetExplicitEntriesFromAcl(self) -> tuple[PyEXPLICIT_ACCESS, ...]: ...

@disjoint_base  # type: ignore[type-var]
class HANDLEType:
    __name__: ClassVar = "PyHANDLE"
    def __new__(cls, *args: Never) -> Never: ...
    @property
    def handle(self) -> int: ...
    def Close(self) -> None: ...
    def close(self) -> None: ...
    def Detach(self) -> Self: ...
    def __bool__(self) -> bool: ...
    def __int__(self) -> int: ...
    # HANDLEType sets a lot more dunder methods, only to make them all raise with `TypeError: bad operand type`

@final
class OVERLAPPEDType:
    __name__: ClassVar = "PyOVERLAPPED"
    Offset: int
    OffsetHigh: int
    object: object
    dword: int
    hEvent: int
    Internal: int
    InternalHigh: int

@disjoint_base
class DEVMODEWType:
    __name__: ClassVar = "PyDEVMODEW"
    def __new__(self, DriverExtra: int = 0) -> Self: ...
    def Clear(self) -> None: ...
    SpecVersion: int
    DriverVersion: int
    @property
    def Size(self) -> int: ...
    @property
    def DriverExtra(self) -> int: ...
    Fields: int
    Orientation: int
    PaperSize: int
    PaperLength: int
    PaperWidth: int
    Position_x: int
    Position_y: int
    DisplayOrientation: int
    DisplayFixedOutput: int
    Scale: int
    Copies: int
    DefaultSource: int
    PrintQuality: int
    Color: int
    Duplex: int
    YResolution: int
    TTOption: int
    Collate: int
    LogPixels: int
    BitsPerPel: int
    PelsWidth: int
    PelsHeight: int
    DisplayFlags: int
    DisplayFrequency: int
    ICMMethod: int
    ICMIntent: int
    MediaType: int
    DitherType: int
    Reserved1: int
    Reserved2: int
    Nup: int
    PanningWidth: int
    PanningHeight: int
    DeviceName: str
    FormName: str

    @property
    def DriverData(self) -> bytes | None: ...
    @DriverData.setter
    def DriverData(self, value: bytes) -> None: ...

@disjoint_base
class WAVEFORMATEXType:
    __name__: ClassVar = "PyWAVEFORMATEX"
    @property
    def wFormatTag(self) -> int: ...
    @property
    def nChannels(self) -> int: ...
    @property
    def nSamplesPerSec(self) -> int: ...
    @property
    def nAvgBytesPerSec(self) -> int: ...
    @property
    def nBlockAlign(self) -> int: ...
    @property
    def wBitsPerSample(self) -> int: ...

DEVMODEType = DEVMODEWType

def DosDateTimeToTime(FatDate: int, FatTime: int, /) -> TimeType: ...
def UnicodeFromRaw(_str: str, /) -> str: ...
def IsTextUnicode(_str: str, flags: int, /) -> tuple[int, int]: ...
def OVERLAPPED() -> OVERLAPPEDType: ...
def IID(iidString: str, is_bytes: bool = ..., /) -> IIDType: ...
def Time(timeRepr: SupportsInt | Sequence[SupportsInt] | TimeType, /) -> TimeType: ...
def CreateGuid() -> IIDType: ...
def ACL(bufSize: int = ..., /) -> ACLType: ...

@overload
def SID(bufSize: int = 32, /) -> SIDType: ...
@overload
def SID(buffer: str | ReadableBuffer, /) -> SIDType: ...
@overload
def SID(idAuthority: _win32typing.SID_IDENTIFIER_AUTHORITY, subAuthorities: Sequence[int], /) -> SIDType: ...

def SECURITY_ATTRIBUTES() -> SECURITY_ATTRIBUTESType: ...
def SECURITY_DESCRIPTOR() -> SECURITY_DESCRIPTORType: ...
def HANDLE() -> HANDLEType: ...
def HKEY() -> _win32typing.PyHKEY: ...
def WAVEFORMATEX() -> WAVEFORMATEXType: ...

@overload
@deprecated("Support for passing two ints to create a 64-bit value is deprecated; pass a single int instead")
def TimeStamp(timestamp: tuple[int, int], /) -> TimeType: ...
@overload
def TimeStamp(timestamp: int, /) -> TimeType: ...

FALSE: Final = False
TRUE: Final = True
WAVE_FORMAT_PCM: int
