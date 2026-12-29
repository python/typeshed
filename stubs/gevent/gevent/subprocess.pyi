import sys
from subprocess import *
from typing import Final

# this is another module we decide to just punt on and trust that gevent's implementation
# at the very least satisfies the stdlib interface.

__all__ = [
    "CalledProcessError",
    "CompletedProcess",
    "DEVNULL",
    "PIPE",
    "Popen",
    "STDOUT",
    "SubprocessError",
    "TimeoutExpired",
    "_USE_POSIX_SPAWN",
    "_use_posix_spawn",
    "call",
    "check_call",
    "check_output",
    "getoutput",
    "getstatusoutput",
    "run",
]

if sys.platform == "win32":
    __all__ += [
        "ABOVE_NORMAL_PRIORITY_CLASS",
        "BELOW_NORMAL_PRIORITY_CLASS",
        "CREATE_BREAKAWAY_FROM_JOB",
        "CREATE_DEFAULT_ERROR_MODE",
        "CREATE_NEW_CONSOLE",
        "CREATE_NEW_PROCESS_GROUP",
        "CREATE_NO_WINDOW",
        "DETACHED_PROCESS",
        "HIGH_PRIORITY_CLASS",
        "IDLE_PRIORITY_CLASS",
        "NORMAL_PRIORITY_CLASS",
        "REALTIME_PRIORITY_CLASS",
        "STARTF_USESHOWWINDOW",
        "STARTF_USESTDHANDLES",
        "STARTUPINFO",
        "STD_ERROR_HANDLE",
        "STD_INPUT_HANDLE",
        "STD_OUTPUT_HANDLE",
        "SW_HIDE",
    ]
    if sys.version_info >= (3, 13):
        __all__ += ["STARTF_FORCEOFFFEEDBACK", "STARTF_FORCEONFEEDBACK"]
else:
    __all__ += ["_posixsubprocess"]
    if sys.version_info >= (3, 11):
        __all__ += ["_fork_exec"]

_USE_POSIX_SPAWN: Final[bool]

def _use_posix_spawn() -> bool: ...

if sys.platform != "win32":
    _posixsubprocess: None

if sys.version_info >= (3, 11):
    _fork_exec: None
