from typing import Final

from paramiko import util as util
from paramiko.agent import Agent as Agent, AgentKey as AgentKey
from paramiko.auth_handler import AuthHandler as AuthHandler
from paramiko.auth_strategy import (
    AuthFailure as AuthFailure,
    AuthResult as AuthResult,
    AuthSource as AuthSource,
    AuthStrategy as AuthStrategy,
    InMemoryPrivateKey as InMemoryPrivateKey,
    NoneAuth as NoneAuth,
    OnDiskPrivateKey as OnDiskPrivateKey,
    Password as Password,
    PrivateKey as PrivateKey,
    SourceResult as SourceResult,
)
from paramiko.channel import (
    Channel as Channel,
    ChannelFile as ChannelFile,
    ChannelStderrFile as ChannelStderrFile,
    ChannelStdinFile as ChannelStdinFile,
)
from paramiko.client import (
    AutoAddPolicy as AutoAddPolicy,
    MissingHostKeyPolicy as MissingHostKeyPolicy,
    RejectPolicy as RejectPolicy,
    SSHClient as SSHClient,
    WarningPolicy as WarningPolicy,
)
from paramiko.common import (
    AUTH_FAILED as AUTH_FAILED,
    AUTH_PARTIALLY_SUCCESSFUL as AUTH_PARTIALLY_SUCCESSFUL,
    AUTH_SUCCESSFUL as AUTH_SUCCESSFUL,
    OPEN_FAILED_ADMINISTRATIVELY_PROHIBITED as OPEN_FAILED_ADMINISTRATIVELY_PROHIBITED,
    OPEN_FAILED_CONNECT_FAILED as OPEN_FAILED_CONNECT_FAILED,
    OPEN_FAILED_RESOURCE_SHORTAGE as OPEN_FAILED_RESOURCE_SHORTAGE,
    OPEN_FAILED_UNKNOWN_CHANNEL_TYPE as OPEN_FAILED_UNKNOWN_CHANNEL_TYPE,
    OPEN_SUCCEEDED as OPEN_SUCCEEDED,
    io_sleep as io_sleep,
)
from paramiko.config import SSHConfig as SSHConfig, SSHConfigDict as SSHConfigDict
from paramiko.ecdsakey import ECDSAKey as ECDSAKey
from paramiko.ed25519key import Ed25519Key as Ed25519Key
from paramiko.file import BufferedFile as BufferedFile
from paramiko.hostkeys import HostKeys as HostKeys
from paramiko.message import Message as Message
from paramiko.packet import Packetizer as Packetizer
from paramiko.pkey import PKey as PKey, PublicBlob as PublicBlob, UnknownKeyType as UnknownKeyType
from paramiko.proxy import ProxyCommand as ProxyCommand
from paramiko.rsakey import RSAKey as RSAKey
from paramiko.server import (
    InteractiveQuery as InteractiveQuery,
    ServerInterface as ServerInterface,
    SubsystemHandler as SubsystemHandler,
)
from paramiko.sftp import (
    SFTP_BAD_MESSAGE as SFTP_BAD_MESSAGE,
    SFTP_CONNECTION_LOST as SFTP_CONNECTION_LOST,
    SFTP_EOF as SFTP_EOF,
    SFTP_FAILURE as SFTP_FAILURE,
    SFTP_NO_CONNECTION as SFTP_NO_CONNECTION,
    SFTP_NO_SUCH_FILE as SFTP_NO_SUCH_FILE,
    SFTP_OK as SFTP_OK,
    SFTP_OP_UNSUPPORTED as SFTP_OP_UNSUPPORTED,
    SFTP_PERMISSION_DENIED as SFTP_PERMISSION_DENIED,
    BaseSFTP as BaseSFTP,
    SFTPError as SFTPError,
)
from paramiko.sftp_attr import SFTPAttributes as SFTPAttributes
from paramiko.sftp_client import SFTP as SFTP, SFTPClient as SFTPClient
from paramiko.sftp_file import SFTPFile as SFTPFile
from paramiko.sftp_handle import SFTPHandle as SFTPHandle
from paramiko.sftp_server import SFTPServer as SFTPServer
from paramiko.sftp_si import SFTPServerInterface as SFTPServerInterface
from paramiko.ssh_exception import (
    AuthenticationException as AuthenticationException,
    BadAuthenticationType as BadAuthenticationType,
    BadHostKeyException as BadHostKeyException,
    ChannelException as ChannelException,
    ConfigParseError as ConfigParseError,
    CouldNotCanonicalize as CouldNotCanonicalize,
    IncompatiblePeer as IncompatiblePeer,
    MessageOrderError as MessageOrderError,
    PasswordRequiredException as PasswordRequiredException,
    ProxyCommandFailure as ProxyCommandFailure,
    SSHException as SSHException,
)
from paramiko.transport import (
    SecurityOptions as SecurityOptions,
    ServiceRequestingTransport as ServiceRequestingTransport,
    Transport as Transport,
)

__version__: Final[str]
__author__: Final[str]
__license__: Final[str]
key_classes: list[type[PKey]]
