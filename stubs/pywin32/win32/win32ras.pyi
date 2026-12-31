from _typeshed import Incomplete
from collections.abc import Callable, Iterable
from typing import Final, Literal

import _win32typing
from win32.lib.pywintypes import error as error

def CreatePhonebookEntry(hWnd: int | _win32typing.PyHANDLE | None, fileName: str = ..., /) -> None: ...
def Dial(
    dialExtensions: _win32typing.PyRASDIALEXTENSIONS | None,
    fileName: str | None,
    RasDialParams: Iterable[str],
    callback: int | Callable[..., Incomplete] | None,
    /,
) -> tuple[int, int]: ...
def EditPhonebookEntry(hWnd: int | _win32typing.PyHANDLE | None, fileName: str | None, entryName: str, /) -> None: ...
def EnumConnections() -> list[tuple[int, str, str, str]]: ...
def EnumEntries(reserved: str | None = None, fileName: str | None = None, /) -> tuple[str, ...]: ...
def GetConnectStatus(hrasconn: int | _win32typing.PyHANDLE | None, /) -> tuple[int, int, str, str]: ...
def GetEapUserIdentity(
    phoneBook: str | None, entry: str, flags: int, hwnd: int | _win32typing.PyHANDLE | None = None, /
) -> _win32typing.PyRASEAPUSERIDENTITY | None: ...
def GetEntryDialParams(fileName: str | None, entryName: str, /) -> tuple[tuple[str, str, str, str, str, str], bool]: ...
def GetErrorString(error: int, /) -> str: ...
def HangUp(hras: int | _win32typing.PyHANDLE | None, /) -> None: ...
def IsHandleValid(hras: int | _win32typing.PyHANDLE | None, /) -> bool: ...
def SetEntryDialParams(fileName: str | None, RasDialParams: Iterable[str], bSavePassword: bool | Literal[0, 1], /) -> None: ...
def RASDIALEXTENSIONS() -> _win32typing.PyRASDIALEXTENSIONS: ...

RASCS_OpenPort: Final = 0
RASCS_PortOpened: Final = 1
RASCS_ConnectDevice: Final = 2
RASCS_DeviceConnected: Final = 3
RASCS_AllDevicesConnected: Final = 4
RASCS_Authenticate: Final = 5
RASCS_AuthNotify: Final = 6
RASCS_AuthRetry: Final = 7
RASCS_AuthCallback: Final = 8
RASCS_AuthChangePassword: Final = 9
RASCS_AuthProject: Final = 10
RASCS_AuthLinkSpeed: Final = 11
RASCS_AuthAck: Final = 12
RASCS_ReAuthenticate: Final = 13
RASCS_Authenticated: Final = 14
RASCS_PrepareForCallback: Final = 15
RASCS_WaitForModemReset: Final = 16
RASCS_WaitForCallback: Final = 17
RASCS_Projected: Final = 18
RASCS_StartAuthentication: Final = 19
RASCS_CallbackComplete: Final = 20
RASCS_LogonNetwork: Final = 21
RASCS_Interactive: Final = 0x1000
RASCS_RetryAuthentication: Final = 0x1001
RASCS_CallbackSetByCaller: Final = 0x1002
RASCS_PasswordExpired: Final = 0x1003
RASCS_Connected: Final = 0x2000
RASCS_Disconnected: Final = 0x2001
RASEAPF_NonInteractive: Final = 0x00000002
RASEAPF_Logon: Final = 0x00000004
RASEAPF_Preview: Final = 0x00000008
