from typing import Final

def WTSOpenServer(ServerName: str) -> int: ...
def WTSCloseServer(Server: int) -> None: ...
def WTSQueryUserConfig(ServerName: str, UserName: str, WTSConfigClass): ...
def WTSSetUserConfig(ServerName: str, UserName: str, WTSConfigClass, Buffer) -> None: ...
def WTSEnumerateServers(DomainName: str | None = ..., Version: int = ..., Reserved=...) -> tuple[str, ...]: ...
def WTSEnumerateSessions(Server: int = ..., Version: int = ..., Reserved=...) -> tuple[dict[str, str | int], ...]: ...
def WTSLogoffSession(Server: int, SessionId: int, Wait: bool) -> None: ...
def WTSDisconnectSession(Server: int, SessionId: int, Wait: bool) -> None: ...
def WTSQuerySessionInformation(Server: int, SessionId: int, WTSInfoClass: int) -> str: ...
def WTSEnumerateProcesses(Server: int = ..., Version: int = ..., Reserved: int = ...) -> tuple[str, ...]: ...
def WTSQueryUserToken(SessionId) -> int: ...
def WTSShutdownSystem(Server: int, ShutdownFlag) -> None: ...
def WTSTerminateProcess(Server: int, ProcessId, ExitCode) -> None: ...
def ProcessIdToSessionId(ProcessId): ...
def WTSGetActiveConsoleSessionId(): ...
def WTSRegisterSessionNotification(Wnd: int, Flags) -> None: ...
def WTSUnRegisterSessionNotification(Wnd: int) -> None: ...
def WTSWaitSystemEvent(Server: int = ..., EventMask=...): ...
def WTSSendMessage(Server: int, SessionId, Title: str, Message: str, Style, Timeout, Wait): ...

WTSActive: Final = 0
WTSConnected: Final = 1
WTSConnectQuery: Final = 2
WTSShadow: Final = 3
WTSDisconnected: Final = 4
WTSIdle: Final = 5
WTSListen: Final = 6
WTSReset: Final = 7
WTSDown: Final = 8
WTSInit: Final = 9
WTSInitialProgram: Final = 0
WTSApplicationName: Final = 1
WTSWorkingDirectory: Final = 2
WTSOEMId: Final = 3
WTSSessionId: Final = 4
WTSUserName: Final = 5
WTSWinStationName: Final = 6
WTSDomainName: Final = 7
WTSConnectState: Final = 8
WTSClientBuildNumber: Final = 9
WTSClientName: Final = 10
WTSClientDirectory: Final = 11
WTSClientProductId: Final = 12
WTSClientHardwareId: Final = 13
WTSClientAddress: Final = 14
WTSClientDisplay: Final = 15
WTSClientProtocolType: Final = 16
WTSIsRemoteSession: Final = 29
WTSUserConfigInitialProgram: Final = 0
WTSUserConfigWorkingDirectory: Final = 1
WTSUserConfigfInheritInitialProgram: Final = 2
WTSUserConfigfAllowLogonTerminalServer: Final = 3
WTSUserConfigTimeoutSettingsConnections: Final = 4
WTSUserConfigTimeoutSettingsDisconnections: Final = 5
WTSUserConfigTimeoutSettingsIdle: Final = 6
WTSUserConfigfDeviceClientDrives: Final = 7
WTSUserConfigfDeviceClientPrinters: Final = 8
WTSUserConfigfDeviceClientDefaultPrinter: Final = 9
WTSUserConfigBrokenTimeoutSettings: Final = 10
WTSUserConfigReconnectSettings: Final = 11
WTSUserConfigModemCallbackSettings: Final = 12
WTSUserConfigModemCallbackPhoneNumber: Final = 13
WTSUserConfigShadowingSettings: Final = 14
WTSUserConfigTerminalServerProfilePath: Final = 15
WTSUserConfigTerminalServerHomeDir: Final = 16
WTSUserConfigTerminalServerHomeDirDrive: Final = 17
WTSUserConfigfTerminalServerRemoteHomeDir: Final = 18
WTS_EVENT_NONE: Final = 0x00000000
WTS_EVENT_CREATE: Final = 0x00000001
WTS_EVENT_DELETE: Final = 0x00000002
WTS_EVENT_RENAME: Final = 0x00000004
WTS_EVENT_CONNECT: Final = 0x00000008
WTS_EVENT_DISCONNECT: Final = 0x00000010
WTS_EVENT_LOGON: Final = 0x00000020
WTS_EVENT_LOGOFF: Final = 0x00000040
WTS_EVENT_STATECHANGE: Final = 0x00000080
WTS_EVENT_LICENSE: Final = 0x00000100
WTS_EVENT_ALL: Final = 0x7FFFFFFF
WTS_EVENT_FLUSH: Final = 0x80000000
WTSVirtualClientData: Final[int]
WTSVirtualFileHandle: Final[int]
WTS_PROTOCOL_TYPE_CONSOLE: Final = 0
WTS_PROTOCOL_TYPE_ICA: Final = 1
WTS_PROTOCOL_TYPE_RDP: Final = 2
WTS_WSD_LOGOFF: Final = 0x00000001
WTS_WSD_SHUTDOWN: Final = 0x00000002
WTS_WSD_REBOOT: Final = 0x00000004
WTS_WSD_POWEROFF: Final = 0x00000008
WTS_WSD_FASTREBOOT: Final = 0x00000010
WTS_CURRENT_SERVER: Final = 0
WTS_CURRENT_SERVER_HANDLE: Final = 0
WTS_CURRENT_SESSION: Final[int]
WTS_CURRENT_SERVER_NAME: Final = None
NOTIFY_FOR_THIS_SESSION: Final = 0
NOTIFY_FOR_ALL_SESSIONS: Final = 1
