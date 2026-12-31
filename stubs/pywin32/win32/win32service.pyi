from _typeshed import Incomplete
from collections.abc import Iterable
from typing import Final

import _win32typing
from win32.lib.pywintypes import error as error

def GetThreadDesktop(ThreadId: int, /) -> _win32typing.PyHDESK: ...
def EnumWindowStations() -> tuple[tuple[str, Incomplete], ...]: ...
def GetUserObjectInformation(Handle: int, _type, /) -> None: ...
def SetUserObjectInformation(Handle: int, info, _type, /) -> None: ...
def OpenWindowStation(szWinSta, Inherit, DesiredAccess, /) -> _win32typing.PyHWINSTA: ...
def OpenDesktop(szDesktop, Flags, Inherit, DesiredAccess, /) -> _win32typing.PyHDESK: ...
def CreateDesktop(
    Desktop, Flags, DesiredAccess, SecurityAttributes: _win32typing.PySECURITY_ATTRIBUTES, /
) -> _win32typing.PyHDESK: ...
def OpenInputDesktop(Flags, Inherit, DesiredAccess, /) -> _win32typing.PyHDESK: ...
def GetProcessWindowStation() -> _win32typing.PyHWINSTA: ...
def CreateWindowStation(
    WindowStation, Flags, DesiredAccess, SecurityAttributes: _win32typing.PySECURITY_ATTRIBUTES, /
) -> _win32typing.PyHWINSTA: ...
def EnumServicesStatus(
    hSCManager: _win32typing.PySC_HANDLE | int, ServiceType: int = ..., ServiceState: int = ..., /
) -> tuple[Incomplete, ...]: ...
def EnumServicesStatusEx(
    SCManager: _win32typing.PySC_HANDLE, ServiceType, ServiceState, InfoLevel, GroupName: Incomplete | None = ..., /
) -> tuple[Incomplete, ...]: ...
def EnumDependentServices(hService: _win32typing.PySC_HANDLE, ServiceState, /) -> tuple[Incomplete, ...]: ...
def QueryServiceConfig(hService: _win32typing.PySC_HANDLE, /): ...
def StartService(hService: _win32typing.PySC_HANDLE, args: Iterable[str] | None, /) -> None: ...
def OpenService(scHandle: _win32typing.PySC_HANDLE, name: str, desiredAccess, /) -> _win32typing.PySC_HANDLE: ...
def OpenSCManager(machineName: str | None, dbName: str | None, desiredAccess: int, /) -> _win32typing.PySC_HANDLE: ...
def CloseServiceHandle(scHandle: _win32typing.PySC_HANDLE, /) -> None: ...
def QueryServiceStatus(hService: _win32typing.PySC_HANDLE, /) -> _win32typing.SERVICE_STATUS: ...
def QueryServiceStatusEx(hService: _win32typing.PySC_HANDLE, /) -> _win32typing.SERVICE_STATUS_PROCESS: ...
def SetServiceObjectSecurity(
    Handle: _win32typing.PySC_HANDLE, SecurityInformation, SecurityDescriptor: _win32typing.PySECURITY_DESCRIPTOR, /
) -> None: ...
def QueryServiceObjectSecurity(
    Handle: _win32typing.PySC_HANDLE, SecurityInformation, /
) -> _win32typing.PySECURITY_DESCRIPTOR: ...
def GetServiceKeyName(hSCManager: _win32typing.PySC_HANDLE, DisplayName, /): ...
def GetServiceDisplayName(hSCManager: _win32typing.PySC_HANDLE, ServiceName, /): ...
def SetServiceStatus(scHandle, serviceStatus: _win32typing.SERVICE_STATUS, /) -> None: ...
def ControlService(scHandle: _win32typing.PySC_HANDLE, code, /) -> _win32typing.SERVICE_STATUS: ...
def DeleteService(scHandle: _win32typing.PySC_HANDLE, /) -> None: ...
def CreateService(
    scHandle: _win32typing.PySC_HANDLE,
    name: str,
    displayName: str,
    desiredAccess: int,
    serviceType: int,
    startType: int,
    errorControl: int,
    binaryFile: str,
    loadOrderGroup: str | None,
    bFetchTag: bool,
    serviceDeps: Iterable[Incomplete] | None,
    acctName: str | None,
    password: str | None,
    /,
) -> _win32typing.PySC_HANDLE: ...
def ChangeServiceConfig(
    hService: _win32typing.PySC_HANDLE,
    serviceType: int,
    startType: int,
    errorControl: int,
    binaryFile: str | None,
    loadOrderGroup: str | None,
    bFetchTag: bool,
    serviceDeps: Iterable[Incomplete] | None,
    acctName: str | None,
    password: str | None,
    displayName: str | None,
    /,
): ...
def LockServiceDatabase(sc_handle: _win32typing.PySC_HANDLE, /): ...
def UnlockServiceDatabase(lock, /): ...
def QueryServiceLockStatus(hSCManager: _win32typing.PySC_HANDLE, /) -> tuple[Incomplete, str, Incomplete]: ...
def ChangeServiceConfig2(hService: _win32typing.PySC_HANDLE, InfoLevel, info, /) -> None: ...
def QueryServiceConfig2(hService: _win32typing.PySC_HANDLE, InfoLevel, /): ...

SERVICE_WIN32: Final[int]
SERVICE_DRIVER: Final[int]
SERVICE_ACTIVE: Final = 0x00000001
SERVICE_INACTIVE: Final = 0x00000002
SERVICE_STATE_ALL: Final = 0x00000003
SERVICE_CONTROL_STOP: Final = 0x00000001
SERVICE_CONTROL_PAUSE: Final = 0x00000002
SERVICE_CONTROL_CONTINUE: Final = 0x00000003
SERVICE_CONTROL_INTERROGATE: Final = 0x00000004
SERVICE_CONTROL_SHUTDOWN: Final = 0x00000005
SERVICE_CONTROL_PARAMCHANGE: Final = 0x00000006
SERVICE_CONTROL_NETBINDADD: Final = 0x00000007
SERVICE_CONTROL_NETBINDREMOVE: Final = 0x00000008
SERVICE_CONTROL_NETBINDENABLE: Final = 0x00000009
SERVICE_CONTROL_NETBINDDISABLE: Final = 0x0000000A
SERVICE_CONTROL_DEVICEEVENT: Final = 0x0000000B
SERVICE_CONTROL_HARDWAREPROFILECHANGE: Final = 0x0000000C
SERVICE_CONTROL_POWEREVENT: Final = 0x0000000D
SERVICE_CONTROL_SESSIONCHANGE: Final = 0x0000000E
SERVICE_CONTROL_PRESHUTDOWN: Final = 0x0000000F
SC_MANAGER_ALL_ACCESS: Final = 0xF003F
SC_MANAGER_CONNECT: Final = 0x0001
SC_MANAGER_CREATE_SERVICE: Final = 0x0002
SC_MANAGER_ENUMERATE_SERVICE: Final = 0x0004
SC_MANAGER_LOCK: Final = 0x0008
SC_MANAGER_QUERY_LOCK_STATUS: Final = 0x0010
SC_MANAGER_MODIFY_BOOT_CONFIG: Final = 0x0020
SC_GROUP_IDENTIFIER: Final[int]
SERVICE_WIN32_OWN_PROCESS: Final = 0x00000010
SERVICE_WIN32_SHARE_PROCESS: Final = 0x00000020
SERVICE_KERNEL_DRIVER: Final = 0x00000001
SERVICE_FILE_SYSTEM_DRIVER: Final = 0x00000002
SERVICE_INTERACTIVE_PROCESS: Final = 0x00000100
SERVICE_STOPPED: Final = 0x00000001
SERVICE_START_PENDING: Final = 0x00000002
SERVICE_STOP_PENDING: Final = 0x00000003
SERVICE_RUNNING: Final = 0x00000004
SERVICE_CONTINUE_PENDING: Final = 0x00000005
SERVICE_PAUSE_PENDING: Final = 0x00000006
SERVICE_PAUSED: Final = 0x00000007
SERVICE_ACCEPT_STOP: Final = 0x00000001
SERVICE_ACCEPT_PAUSE_CONTINUE: Final = 0x00000002
SERVICE_ACCEPT_SHUTDOWN: Final = 0x00000004
SERVICE_ACCEPT_PARAMCHANGE: Final = 0x00000008
SERVICE_ACCEPT_NETBINDCHANGE: Final = 0x00000010
SERVICE_ACCEPT_HARDWAREPROFILECHANGE: Final = 0x00000020
SERVICE_ACCEPT_POWEREVENT: Final = 0x00000040
SERVICE_ACCEPT_SESSIONCHANGE: Final = 0x00000080
SERVICE_ACCEPT_PRESHUTDOWN: Final = 0x00000100
SERVICE_BOOT_START: Final = 0x00000000
SERVICE_SYSTEM_START: Final = 0x00000001
SERVICE_AUTO_START: Final = 0x00000002
SERVICE_DEMAND_START: Final = 0x00000003
SERVICE_DISABLED: Final = 0x00000004
SERVICE_ERROR_IGNORE: Final = 0x00000000
SERVICE_ERROR_NORMAL: Final = 0x00000001
SERVICE_ERROR_SEVERE: Final = 0x00000002
SERVICE_ERROR_CRITICAL: Final = 0x00000003
SERVICE_ALL_ACCESS: Final = 0xF01FF
SERVICE_CHANGE_CONFIG: Final = 0x0002
SERVICE_ENUMERATE_DEPENDENTS: Final = 0x0008
SERVICE_INTERROGATE: Final = 0x0080
SERVICE_PAUSE_CONTINUE: Final = 0x0040
SERVICE_QUERY_CONFIG: Final = 0x0001
SERVICE_QUERY_STATUS: Final = 0x0004
SERVICE_START: Final = 0x0010
SERVICE_STOP: Final = 0x0020
SERVICE_USER_DEFINED_CONTROL: Final = 0x0100
SERVICE_NO_CHANGE: Final = 0xFFFFFFFF
SERVICE_SPECIFIC_ERROR: Final[int]
UOI_FLAGS: Final = 1
UOI_NAME: Final = 2
UOI_TYPE: Final = 3
UOI_USER_SID: Final = 4
WSF_VISIBLE: Final = 0x0001
DF_ALLOWOTHERACCOUNTHOOK: Final = 0x0001
SERVICE_CONFIG_DESCRIPTION: Final = 1
SERVICE_CONFIG_FAILURE_ACTIONS: Final = 2
SERVICE_CONFIG_DELAYED_AUTO_START_INFO: Final = 3
SERVICE_CONFIG_FAILURE_ACTIONS_FLAG: Final = 4
SERVICE_CONFIG_PRESHUTDOWN_INFO: Final = 7
SERVICE_CONFIG_REQUIRED_PRIVILEGES_INFO: Final = 6
SERVICE_CONFIG_SERVICE_SID_INFO: Final = 5
SC_ENUM_PROCESS_INFO: Final = 0
SERVICE_SID_TYPE_NONE: Final = 0x00000000
SERVICE_SID_TYPE_RESTRICTED: Final = 0x00000003
SERVICE_SID_TYPE_UNRESTRICTED: Final = 0x00000001
SC_ACTION_NONE: Final = 0
SC_ACTION_REBOOT: Final = 2
SC_ACTION_RESTART: Final = 1
SC_ACTION_RUN_COMMAND: Final = 3
DBT_DEVICEARRIVAL: Final = 0x8000
DBT_DEVICEQUERYREMOVE: Final = 0x8001
DBT_DEVICEQUERYREMOVEFAILED: Final = 0x8002
DBT_DEVICEREMOVEPENDING: Final = 0x8003
DBT_DEVICEREMOVECOMPLETE: Final = 0x8004
DBT_DEVICETYPESPECIFIC: Final = 0x8005
DBT_CUSTOMEVENT: Final = 0x8006
DBT_QUERYCHANGECONFIG: Final = 0x0017
DBT_CONFIGCHANGED: Final = 0x0018
DBT_CONFIGCHANGECANCELED: Final = 0x0019
UNICODE: Final = 1
HDESKType = _win32typing.PyHDESK
HWINSTAType = _win32typing.PyHWINSTA
