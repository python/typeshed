from _typeshed import Incomplete
from typing import Final

def CredMarshalCredential(CredType, Credential: str) -> str: ...
def CredUnmarshalCredential(MarshaledCredential: str) -> tuple[Incomplete, str]: ...
def CredIsMarshaledCredential(MarshaledCredential: str) -> bool: ...
def CredEnumerate(Filter: str | None = ..., Flags: int = ...) -> tuple[dict[str, Incomplete], ...]: ...
def CredGetTargetInfo(TargetName: str, Flags: int = ...): ...
def CredGetSessionTypes(MaximumPersistCount: int = 7) -> tuple[int, ...]: ...
def CredWriteDomainCredentials(TargetInfo, Credential, Flags: int = ...) -> None: ...
def CredReadDomainCredentials(TargetInfo, Flags: int = ...) -> tuple[Incomplete, ...]: ...
def CredDelete(TargetName: str, Type, Flags: int = ...) -> None: ...
def CredWrite(Credential, Flags: int = ...) -> None: ...
def CredRead(TargetName: str, Type, Flags: int = ...): ...
def CredRename(OldTargetName: str, NewTargetName: str, Type, Flags: int = ...): ...
def CredUICmdLinePromptForCredentials(
    TargetName: str, AuthError: int = ..., UserName: str | None = ..., Password: str | None = ..., Save: int = ..., Flags=...
) -> tuple[str, str, Incomplete]: ...
def CredUIPromptForCredentials(
    TargetName: str,
    AuthError: int = ...,
    UserName: str | None = ...,
    Password: str | None = ...,
    Save: bool = ...,
    Flags: int = ...,
    UiInfo: Incomplete | None = ...,
) -> tuple[str, str, Incomplete]: ...
def CredUIConfirmCredentials(TargetName: str, Confirm) -> None: ...
def CredUIReadSSOCredW(Realm: str | None = ...) -> str: ...
def CredUIStoreSSOCredW(Realm: str, Username: str, Password: str, Persist) -> None: ...
def CredUIParseUserName(UserName: str) -> tuple[str, str]: ...

CertCredential: Final = 1
UsernameTargetCredential: Final = 2
CRED_TYPE_GENERIC: Final = 1
CRED_TYPE_DOMAIN_PASSWORD: Final = 2
CRED_TYPE_DOMAIN_CERTIFICATE: Final = 3
CRED_TYPE_DOMAIN_VISIBLE_PASSWORD: Final = 4
CRED_TYPE_GENERIC_CERTIFICATE: Final = 5
CRED_TYPE_DOMAIN_EXTENDED: Final = 6
CRED_TYPE_MAXIMUM: Final = 7
CRED_TYPE_MAXIMUM_EX: Final = 1007
CRED_FLAGS_PROMPT_NOW: Final = 2
CRED_FLAGS_USERNAME_TARGET: Final = 4
CRED_FLAGS_PASSWORD_FOR_CERT: Final = 0x0001
CRED_FLAGS_OWF_CRED_BLOB: Final = 0x0008
CRED_FLAGS_VALID_FLAGS: Final = 0xF0FF
CRED_PERSIST_NONE: Final = 0
CRED_PERSIST_SESSION: Final = 1
CRED_PERSIST_LOCAL_MACHINE: Final = 2
CRED_PERSIST_ENTERPRISE: Final = 3
CRED_TI_SERVER_FORMAT_UNKNOWN: Final = 1
CRED_TI_DOMAIN_FORMAT_UNKNOWN: Final = 2
CRED_TI_ONLY_PASSWORD_REQUIRED: Final = 4
CRED_TI_USERNAME_TARGET: Final = 0x0008
CRED_TI_CREATE_EXPLICIT_CRED: Final = 0x0010
CRED_TI_WORKGROUP_MEMBER: Final = 0x0020
CRED_TI_VALID_FLAGS: Final = 0xF07F
CRED_ALLOW_NAME_RESOLUTION: Final = 0x1
CRED_CACHE_TARGET_INFORMATION: Final = 0x1
CRED_PRESERVE_CREDENTIAL_BLOB: Final = 0x1
CREDUI_FLAGS_PROMPT_VALID: Final[int]
CREDUI_FLAGS_INCORRECT_PASSWORD: Final = 0x00001
CREDUI_FLAGS_DO_NOT_PERSIST: Final = 0x00002
CREDUI_FLAGS_REQUEST_ADMINISTRATOR: Final = 0x00004
CREDUI_FLAGS_EXCLUDE_CERTIFICATES: Final = 0x00008
CREDUI_FLAGS_REQUIRE_CERTIFICATE: Final = 0x00010
CREDUI_FLAGS_SHOW_SAVE_CHECK_BOX: Final = 0x00040
CREDUI_FLAGS_ALWAYS_SHOW_UI: Final = 0x00080
CREDUI_FLAGS_REQUIRE_SMARTCARD: Final = 0x00100
CREDUI_FLAGS_PASSWORD_ONLY_OK: Final = 0x00200
CREDUI_FLAGS_VALIDATE_USERNAME: Final = 0x00400
CREDUI_FLAGS_COMPLETE_USERNAME: Final = 0x00800
CREDUI_FLAGS_PERSIST: Final = 0x01000
CREDUI_FLAGS_SERVER_CREDENTIAL: Final = 0x04000
CREDUI_FLAGS_EXPECT_CONFIRMATION: Final = 0x20000
CREDUI_FLAGS_GENERIC_CREDENTIALS: Final = 0x40000
CREDUI_FLAGS_USERNAME_TARGET_CREDENTIALS: Final = 0x80000
CREDUI_FLAGS_KEEP_USERNAME: Final = 0x100000
CRED_MAX_STRING_LENGTH: Final = 256
CRED_MAX_USERNAME_LENGTH: Final = 513
CRED_MAX_GENERIC_TARGET_NAME_LENGTH: Final = 32767
CRED_MAX_DOMAIN_TARGET_NAME_LENGTH: Final = 337
CRED_MAX_VALUE_SIZE: Final = 256
CRED_MAX_ATTRIBUTES: Final = 64
CREDUI_MAX_MESSAGE_LENGTH: Final = 1024
CREDUI_MAX_CAPTION_LENGTH: Final = 128
CREDUI_MAX_GENERIC_TARGET_LENGTH: Final[int]
CREDUI_MAX_DOMAIN_TARGET_LENGTH: Final[int]
CREDUI_MAX_USERNAME_LENGTH: Final[int]
CREDUI_MAX_PASSWORD_LENGTH: Final[int]
CRED_ENUMERATE_ALL_CREDENTIALS: Final = 0x1
