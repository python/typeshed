from typing import Final, Literal, overload

import _win32typing

def OpenPrinter(printer: str, Defaults: _win32typing.PrinterDefaults | None = None, /) -> _win32typing.PyPrinterHANDLE: ...

@overload
def GetPrinter(hPrinter: _win32typing.PyPrinterHANDLE, /) -> _win32typing.PrinterInfo2Tuple: ...
@overload
def GetPrinter(hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[1], /) -> _win32typing.PrinterInfo1: ...
@overload
def GetPrinter(hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[2], /) -> _win32typing.PrinterInfo2: ...
@overload
def GetPrinter(hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[3], /) -> _win32typing.PrinterInfo3: ...
@overload
def GetPrinter(hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[4], /) -> _win32typing.PrinterInfo4: ...
@overload
def GetPrinter(hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[5], /) -> _win32typing.PrinterInfo5: ...
@overload
def GetPrinter(hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[6], /) -> _win32typing.PrinterInfo6: ...
@overload
def GetPrinter(hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[7], /) -> _win32typing.PrinterInfo7: ...
@overload
def GetPrinter(hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[8, 9], /) -> _win32typing.PrinterInfo89: ...

@overload
def SetPrinter(hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[0], pPrinter: int | None, Command: int, /) -> None: ...
@overload
def SetPrinter(
    hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[2], pPrinter: _win32typing.PrinterInfo2, Command: Literal[0], /
) -> None: ...
@overload
def SetPrinter(
    hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[3], pPrinter: _win32typing.PrinterInfo3, Command: Literal[0], /
) -> None: ...
@overload
def SetPrinter(
    hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[4], pPrinter: _win32typing.PrinterInfo4, Command: Literal[0], /
) -> None: ...
@overload
def SetPrinter(
    hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[5], pPrinter: _win32typing.PrinterInfo5, Command: Literal[0], /
) -> None: ...
@overload
def SetPrinter(
    hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[6], pPrinter: _win32typing.PrinterInfo6, Command: Literal[0], /
) -> None: ...
@overload
def SetPrinter(
    hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[7], pPrinter: _win32typing.PrinterInfo7, Command: Literal[0], /
) -> None: ...
@overload
def SetPrinter(
    hPrinter: _win32typing.PyPrinterHANDLE, Level: Literal[8, 9], pPrinter: _win32typing.PrinterInfo89, Command: Literal[0], /
) -> None: ...

def ClosePrinter(hPrinter: _win32typing.PyPrinterHANDLE, /) -> None: ...
def AddPrinterConnection(printer: str, /) -> None: ...
def DeletePrinterConnection(printer: str, /) -> None: ...

@overload
def EnumPrinters(flags: int, name: str | None = None, level: Literal[1] = 1, /) -> tuple[_win32typing.PrinterInfo1Tuple, ...]: ...
@overload
def EnumPrinters(flags: int, name: str | None, level: Literal[2], /) -> tuple[_win32typing.PrinterInfo2, ...]: ...
@overload
def EnumPrinters(flags: int, name: str | None, level: Literal[4], /) -> tuple[_win32typing.PrinterInfo4, ...]: ...
@overload
def EnumPrinters(flags: int, name: str | None, level: Literal[5], /) -> tuple[_win32typing.PrinterInfo5, ...]: ...

def GetDefaultPrinter() -> str: ...
def GetDefaultPrinterW() -> str: ...
def SetDefaultPrinter(printer: str, /) -> None: ...
def SetDefaultPrinterW(Printer: str | None, /) -> None: ...
def StartDocPrinter(
    hprinter: _win32typing.PyPrinterHANDLE, level: Literal[1], tuple: tuple[str, str | None, str | None], /
) -> int: ...
def EndDocPrinter(hPrinter: _win32typing.PyPrinterHANDLE, /) -> None: ...
def AbortPrinter(hPrinter: _win32typing.PyPrinterHANDLE, /) -> None: ...
def StartPagePrinter(hprinter: _win32typing.PyPrinterHANDLE, /) -> None: ...
def EndPagePrinter(hprinter: _win32typing.PyPrinterHANDLE, /) -> None: ...
def StartDoc(hdc: int, docinfo: tuple[str, str | None, str | None, int], /) -> int: ...
def EndDoc(hdc: int, /) -> None: ...
def AbortDoc(hdc: int, /) -> None: ...
def StartPage(hdc: int, /) -> None: ...
def EndPage(hdc: int, /) -> None: ...
def WritePrinter(hprinter: _win32typing.PyPrinterHANDLE, buf: bytes | bytearray | memoryview, /) -> int: ...

@overload
def EnumJobs(
    hPrinter: _win32typing.PyPrinterHANDLE, FirstJob: int, NoJobs: int, Level: Literal[1] = 1, /
) -> tuple[_win32typing.JobInfo1, ...]: ...
@overload
def EnumJobs(
    hPrinter: _win32typing.PyPrinterHANDLE, FirstJob: int, NoJobs: int, Level: Literal[2], /
) -> tuple[_win32typing.JobInfo2, ...]: ...
@overload
def EnumJobs(
    hPrinter: _win32typing.PyPrinterHANDLE, FirstJob: int, NoJobs: int, Level: Literal[3], /
) -> tuple[_win32typing.JobInfo3, ...]: ...

@overload
def GetJob(hPrinter: _win32typing.PyPrinterHANDLE, JobID: int, Level: Literal[1] = 1, /) -> _win32typing.JobInfo1: ...
@overload
def GetJob(hPrinter: _win32typing.PyPrinterHANDLE, JobID: int, Level: Literal[2], /) -> _win32typing.JobInfo2: ...
@overload
def GetJob(hPrinter: _win32typing.PyPrinterHANDLE, JobID: int, Level: Literal[3], /) -> _win32typing.JobInfo3: ...

@overload
def SetJob(hPrinter: _win32typing.PyPrinterHANDLE, JobID: int, Level: Literal[0], JobInfo: None, Command: int, /) -> None: ...
@overload
def SetJob(
    hPrinter: _win32typing.PyPrinterHANDLE, JobID: int, Level: Literal[1], JobInfo: _win32typing.JobInfo1, Command: int, /
) -> None: ...
@overload
def SetJob(
    hPrinter: _win32typing.PyPrinterHANDLE, JobID: int, Level: Literal[2], JobInfo: _win32typing.JobInfo2, Command: int, /
) -> None: ...
@overload
def SetJob(
    hPrinter: _win32typing.PyPrinterHANDLE, JobID: int, Level: Literal[3], JobInfo: _win32typing.JobInfo3, Command: int, /
) -> None: ...

def DocumentProperties(
    HWnd: int,
    hPrinter: _win32typing.PyPrinterHANDLE,
    DeviceName: str,
    DevModeOutput: _win32typing.PyDEVMODEW,
    DevModeInput: _win32typing.PyDEVMODEW,
    Mode: int,
    /,
) -> int: ...
def EnumPrintProcessors(Server: str | None = None, Environment: str | None = None, /) -> tuple[str, ...]: ...
def EnumPrintProcessorDatatypes(ServerName: str | None, PrintProcessorName: str, /) -> tuple[str, ...]: ...

@overload
def EnumPrinterDrivers(
    Server: str | None = None, Environment: str | None = None, Level: Literal[1] = 1, /
) -> tuple[_win32typing.DriverInfo1, ...]: ...
@overload
def EnumPrinterDrivers(
    Server: str | None, Environment: str | None, Level: Literal[2], /
) -> tuple[_win32typing.DriverInfo2, ...]: ...
@overload
def EnumPrinterDrivers(
    Server: str | None, Environment: str | None, Level: Literal[3], /
) -> tuple[_win32typing.DriverInfo3, ...]: ...
@overload
def EnumPrinterDrivers(
    Server: str | None, Environment: str | None, Level: Literal[4], /
) -> tuple[_win32typing.DriverInfo4, ...]: ...
@overload
def EnumPrinterDrivers(
    Server: str | None, Environment: str | None, Level: Literal[5], /
) -> tuple[_win32typing.DriverInfo5, ...]: ...
@overload
def EnumPrinterDrivers(
    Server: str | None, Environment: str | None, Level: Literal[6], /
) -> tuple[_win32typing.DriverInfo6, ...]: ...

def EnumForms(hprinter: _win32typing.PyPrinterHANDLE, /) -> tuple[_win32typing.FormInfo1, ...]: ...
def AddForm(hprinter: _win32typing.PyPrinterHANDLE, Form: _win32typing.FormInfo1, /) -> None: ...
def DeleteForm(hprinter: _win32typing.PyPrinterHANDLE, FormName: str, /) -> None: ...
def GetForm(hprinter: _win32typing.PyPrinterHANDLE, FormName: str, /) -> _win32typing.FormInfo1: ...
def SetForm(hprinter: _win32typing.PyPrinterHANDLE, FormName: str, Form: _win32typing.FormInfo1, /) -> None: ...
def AddJob(hprinter: _win32typing.PyPrinterHANDLE, /) -> tuple[str, int]: ...
def ScheduleJob(hprinter: _win32typing.PyPrinterHANDLE, JobId: int, /) -> None: ...

@overload
# DC_MINEXTENT, DC_MAXEXTENT
def DeviceCapabilities(  # type: ignore[overload-overlap]
    Device: str, Port: str, Capability: Literal[4, 5], DEVMODE: _win32typing.PyDEVMODEW | None = None, /
) -> _win32typing.PrinterExtents: ...
@overload
# DC_ENUMRESOLUTIONS
def DeviceCapabilities(  # type: ignore[overload-overlap]
    Device: str, Port: str, Capability: Literal[13], DEVMODE: _win32typing.PyDEVMODEW | None = None, /
) -> tuple[_win32typing.PrinterDpi, ...]: ...
@overload
# DC_PAPERS, DC_BINS, DC_NUP, DC_MEDIATYPES
def DeviceCapabilities(  # type: ignore[overload-overlap]
    Device: str, Port: str, Capability: Literal[2, 6, 33, 35], DEVMODE: _win32typing.PyDEVMODEW | None = None, /
) -> tuple[int, ...]: ...
@overload
# DC_BINNAMES, DC_FILEDEPENDENCIES, DC_PAPERNAMES, DC_PERSONALITY, DC_MEDIAREADY, DC_MEDIATYPENAMES
def DeviceCapabilities(  # type: ignore[overload-overlap]
    Device: str, Port: str, Capability: Literal[12, 14, 16, 25, 29, 34], DEVMODE: _win32typing.PyDEVMODEW | None = None, /
) -> tuple[str, ...]: ...
@overload
# DC_PAPERSIZE
def DeviceCapabilities(  # type: ignore[overload-overlap]
    Device: str, Port: str, Capability: Literal[3], DEVMODE: _win32typing.PyDEVMODEW | None = None, /
) -> tuple[_win32typing.PrinterPaperSize, ...]: ...
@overload
# DC_FIELDS, DC_DUPLEX, DC_SIZE, DC_EXTRA, DC_VERSION, DC_DRIVER, DC_TRUETYPE, DC_ORIENTATION, DC_COPIES
# DC_COLLATE, DC_PRINTRATE, DC_PRINTRATEUNIT, DC_PRINTERMEM, DC_STAPLE, DC_PRINTRATEPPM, DC_COLORDEVICE
def DeviceCapabilities(  # type: ignore[overload-overlap]
    Device: str,
    Port: str,
    Capability: Literal[1, 7, 8, 9, 10, 11, 15, 17, 18, 22, 26, 27, 28, 30, 31, 32],
    DEVMODE: _win32typing.PyDEVMODEW | None = None,
    /,
) -> int: ...
@overload
def DeviceCapabilities(Device: str, Port: str, Capability: int, DEVMODE: _win32typing.PyDEVMODEW | None = None, /) -> int: ...

def GetDeviceCaps(hdc: int | _win32typing.PyHANDLE, Index: int, /) -> int: ...

@overload
def EnumMonitors(Name: str | None, Level: Literal[1], /) -> tuple[_win32typing.MonitorInfo1, ...]: ...
@overload
def EnumMonitors(Name: str | None, Level: Literal[2], /) -> tuple[_win32typing.MonitorInfo2, ...]: ...

@overload
def EnumPorts(Name: str | None, Level: Literal[1], /) -> tuple[_win32typing.PortInfo1, ...]: ...
@overload
def EnumPorts(Name: str | None, Level: Literal[2], /) -> tuple[_win32typing.PortInfo2, ...]: ...

def GetPrintProcessorDirectory(Name: str | None = None, Environment: str | None = None, /) -> str: ...
def GetPrinterDriverDirectory(Name: str | None = None, Environment: str | None = None, /) -> str: ...
def AddPrinter(Name: str | None, Level: Literal[2], pPrinter: _win32typing.PrinterInfo2, /) -> _win32typing.PyPrinterHANDLE: ...
def DeletePrinter(hPrinter: _win32typing.PyPrinterHANDLE, /) -> None: ...
def DeletePrinterDriver(Server: str | None, Environment: str | None, DriverName: str, /) -> None: ...
def DeletePrinterDriverEx(
    Server: str | None, Environment: str | None, DriverName: str, DeleteFlag: int, VersionFlag: Literal[0, 1, 2, 3], /
) -> None: ...
def FlushPrinter(Printer: _win32typing.PyPrinterHANDLE, Buf: bytes, Sleep: int, /) -> int: ...

PRINTER_INFO_1: Final = 1
PRINTER_ENUM_LOCAL: Final = 0x00000002
PRINTER_ENUM_NAME: Final = 0x00000008
PRINTER_ENUM_SHARED: Final = 0x00000020
PRINTER_ENUM_DEFAULT: Final = 0x00000001
PRINTER_ENUM_CONNECTIONS: Final = 0x00000004
PRINTER_ENUM_NETWORK: Final = 0x00000040
PRINTER_ENUM_REMOTE: Final = 0x00000010
PRINTER_ENUM_EXPAND: Final = 0x00004000
PRINTER_ENUM_CONTAINER: Final = 0x00008000
PRINTER_ENUM_ICON1: Final = 0x00010000
PRINTER_ENUM_ICON2: Final = 0x00020000
PRINTER_ENUM_ICON3: Final = 0x00040000
PRINTER_ENUM_ICON4: Final = 0x00080000
PRINTER_ENUM_ICON5: Final = 0x00100000
PRINTER_ENUM_ICON6: Final = 0x00200000
PRINTER_ENUM_ICON7: Final = 0x00400000
PRINTER_ENUM_ICON8: Final = 0x00800000
JOB_STATUS_DELETING: Final = 0x00000004
JOB_STATUS_ERROR: Final = 0x00000002
JOB_STATUS_OFFLINE: Final = 0x00000020
JOB_STATUS_PAPEROUT: Final = 0x00000040
JOB_STATUS_PAUSED: Final = 0x00000001
JOB_STATUS_PRINTED: Final = 0x00000080
JOB_STATUS_PRINTING: Final = 0x00000010
JOB_STATUS_SPOOLING: Final = 0x00000008
JOB_STATUS_DELETED: Final = 0x00000100
JOB_STATUS_BLOCKED_DEVQ: Final = 0x00000200
JOB_STATUS_USER_INTERVENTION: Final = 0x00000400
JOB_STATUS_RESTART: Final = 0x00000800
JOB_STATUS_COMPLETE: Final = 0x00001000
MIN_PRIORITY: Final = 1
MAX_PRIORITY: Final = 99
DEF_PRIORITY: Final = 1
JOB_INFO_1: Final = 1
JOB_CONTROL_CANCEL: Final = 3
JOB_CONTROL_PAUSE: Final = 1
JOB_CONTROL_RESTART: Final = 4
JOB_CONTROL_RESUME: Final = 2
JOB_CONTROL_DELETE: Final = 5
JOB_CONTROL_SENT_TO_PRINTER: Final = 6
JOB_CONTROL_LAST_PAGE_EJECTED: Final = 7
JOB_POSITION_UNSPECIFIED: Final = 0
DI_APPBANDING: Final = 0x00000001
DI_ROPS_READ_DESTINATION: Final = 0x00000002
FORM_USER: Final = 0x00000000
FORM_BUILTIN: Final = 0x00000001
FORM_PRINTER: Final = 0x00000002
SERVER_ACCESS_ADMINISTER: Final = 0x00000001
SERVER_ACCESS_ENUMERATE: Final = 0x00000002
PRINTER_ACCESS_ADMINISTER: Final = 0x00000004
PRINTER_ACCESS_USE: Final = 0x00000008
JOB_ACCESS_ADMINISTER: Final = 0x00000010
JOB_ACCESS_READ: Final = 0x00000020
SERVER_ALL_ACCESS: Final[int]
SERVER_READ: Final[int]
SERVER_WRITE: Final[int]
SERVER_EXECUTE: Final[int]
PRINTER_ALL_ACCESS: Final[int]
PRINTER_READ: Final[int]
PRINTER_WRITE: Final[int]
PRINTER_EXECUTE: Final[int]
JOB_ALL_ACCESS: Final[int]
JOB_READ: Final[int]
JOB_WRITE: Final[int]
JOB_EXECUTE: Final[int]
PRINTER_CONTROL_PAUSE: Final = 1
PRINTER_CONTROL_PURGE: Final = 3
PRINTER_CONTROL_SET_STATUS: Final = 4
PRINTER_CONTROL_RESUME: Final = 2
PRINTER_STATUS_PAUSED: Final = 0x00000001
PRINTER_STATUS_ERROR: Final = 0x00000002
PRINTER_STATUS_PENDING_DELETION: Final = 0x00000004
PRINTER_STATUS_PAPER_JAM: Final = 0x00000008
PRINTER_STATUS_PAPER_OUT: Final = 0x00000010
PRINTER_STATUS_MANUAL_FEED: Final = 0x00000020
PRINTER_STATUS_PAPER_PROBLEM: Final = 0x00000040
PRINTER_STATUS_OFFLINE: Final = 0x00000080
PRINTER_STATUS_IO_ACTIVE: Final = 0x00000100
PRINTER_STATUS_BUSY: Final = 0x00000200
PRINTER_STATUS_PRINTING: Final = 0x00000400
PRINTER_STATUS_OUTPUT_BIN_FULL: Final = 0x00000800
PRINTER_STATUS_NOT_AVAILABLE: Final = 0x00001000
PRINTER_STATUS_WAITING: Final = 0x00002000
PRINTER_STATUS_PROCESSING: Final = 0x00004000
PRINTER_STATUS_INITIALIZING: Final = 0x00008000
PRINTER_STATUS_WARMING_UP: Final = 0x00010000
PRINTER_STATUS_TONER_LOW: Final = 0x00020000
PRINTER_STATUS_NO_TONER: Final = 0x00040000
PRINTER_STATUS_PAGE_PUNT: Final = 0x00080000
PRINTER_STATUS_USER_INTERVENTION: Final = 0x00100000
PRINTER_STATUS_OUT_OF_MEMORY: Final = 0x00200000
PRINTER_STATUS_DOOR_OPEN: Final = 0x00400000
PRINTER_STATUS_SERVER_UNKNOWN: Final = 0x00800000
PRINTER_STATUS_POWER_SAVE: Final = 0x01000000
PRINTER_ATTRIBUTE_QUEUED: Final = 0x00000001
PRINTER_ATTRIBUTE_DIRECT: Final = 0x00000002
PRINTER_ATTRIBUTE_DEFAULT: Final = 0x00000004
PRINTER_ATTRIBUTE_SHARED: Final = 0x00000008
PRINTER_ATTRIBUTE_NETWORK: Final = 0x00000010
PRINTER_ATTRIBUTE_HIDDEN: Final = 0x00000020
PRINTER_ATTRIBUTE_LOCAL: Final = 0x00000040
PRINTER_ATTRIBUTE_ENABLE_DEVQ: Final = 0x00000080
PRINTER_ATTRIBUTE_KEEPPRINTEDJOBS: Final = 0x00000100
PRINTER_ATTRIBUTE_DO_COMPLETE_FIRST: Final = 0x00000200
PRINTER_ATTRIBUTE_WORK_OFFLINE: Final = 0x00000400
PRINTER_ATTRIBUTE_ENABLE_BIDI: Final = 0x00000800
PRINTER_ATTRIBUTE_RAW_ONLY: Final = 0x00001000
PRINTER_ATTRIBUTE_PUBLISHED: Final = 0x00002000
PRINTER_ATTRIBUTE_FAX: Final = 0x00004000
PRINTER_ATTRIBUTE_TS: Final = 0x00008000
DSPRINT_PUBLISH: Final = 0x00000001
DSPRINT_UNPUBLISH: Final = 0x00000004
DSPRINT_UPDATE: Final = 0x00000002
DSPRINT_PENDING: Final = 0x80000000
DSPRINT_REPUBLISH: Final = 0x00000008
PORT_TYPE_WRITE: Final = 0x0001
PORT_TYPE_READ: Final = 0x0002
PORT_TYPE_REDIRECTED: Final = 0x0004
PORT_TYPE_NET_ATTACHED: Final = 0x0008
DPD_DELETE_SPECIFIC_VERSION: Final = 0x00000002
DPD_DELETE_UNUSED_FILES: Final = 0x00000001
DPD_DELETE_ALL_FILES: Final = 0x00000004
PORT_STATUS_OFFLINE: Final = 1
PORT_STATUS_PAPER_JAM: Final = 2
PORT_STATUS_PAPER_OUT: Final = 3
PORT_STATUS_OUTPUT_BIN_FULL: Final = 4
PORT_STATUS_PAPER_PROBLEM: Final = 5
PORT_STATUS_NO_TONER: Final = 6
PORT_STATUS_DOOR_OPEN: Final = 7
PORT_STATUS_USER_INTERVENTION: Final = 8
PORT_STATUS_OUT_OF_MEMORY: Final = 9
PORT_STATUS_TONER_LOW: Final = 10
PORT_STATUS_WARMING_UP: Final = 11
PORT_STATUS_POWER_SAVE: Final = 12
PORT_STATUS_TYPE_ERROR: Final = 1
PORT_STATUS_TYPE_WARNING: Final = 2
PORT_STATUS_TYPE_INFO: Final = 3
