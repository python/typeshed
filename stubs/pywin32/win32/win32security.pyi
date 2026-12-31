from _typeshed import Incomplete
from typing import Final, overload
from typing_extensions import deprecated

import _win32typing
from win32.lib.pywintypes import TimeType, error as error

def DsGetSpn(
    ServiceType,
    ServiceClass: str,
    ServiceName: str,
    InstancePort: int = ...,
    InstanceNames: tuple[str, ...] | None = ...,
    InstancePorts: tuple[Incomplete, ...] | None = ...,
    /,
) -> tuple[str, ...]: ...
def DsWriteAccountSpn(hDS: _win32typing.PyDS_HANDLE, Operation, Account: str, Spns: tuple[str, ...], /) -> None: ...
def DsBind(DomainController: str, DnsDomainName: str, /) -> _win32typing.PyDS_HANDLE: ...
def DsUnBind(hDS: _win32typing.PyDS_HANDLE, /) -> None: ...
def DsGetDcName(
    computerName: str | None = ...,
    domainName: str | None = ...,
    domainGUID: _win32typing.PyIID | None = ...,
    siteName: str | None = ...,
    flags: int = ...,
): ...
def DsCrackNames(
    hds: _win32typing.PyDS_HANDLE, flags, formatOffered, formatDesired, names: list[Incomplete], /
) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def DsListInfoForServer(hds, server: str, /): ...
def DsListServersInSite(hds, site: str, /): ...
def DsListServersForDomainInSite(hds, domain: str, site: str, /): ...
def DsListSites(hds, /): ...
def DsListRoles(hds, /): ...
def DsListDomainsInSite(hds, site: str, /): ...
def ACL(bufSize: int = ..., /) -> _win32typing.PyACL: ...
def SID() -> _win32typing.PySID: ...
def SECURITY_ATTRIBUTES() -> _win32typing.PySECURITY_ATTRIBUTES: ...
def SECURITY_DESCRIPTOR() -> _win32typing.PySECURITY_DESCRIPTOR: ...
def ImpersonateNamedPipeClient(handle, /) -> None: ...
def ImpersonateLoggedOnUser(handle: int, /) -> None: ...
def ImpersonateAnonymousToken(ThreadHandle: int, /) -> None: ...
def IsTokenRestricted(TokenHandle: int | None, /) -> bool: ...
def RevertToSelf() -> None: ...
def LogonUser(Username: str, Domain: str | None, Password: str, LogonType: int, LogonProvider: int) -> _win32typing.PyHANDLE: ...
def LogonUserEx(
    Username: str, Domain: str, Password: str, LogonType, LogonProvider
) -> tuple[int, _win32typing.PySID, Incomplete, Incomplete]: ...
def LookupAccountName(systemName: str | None, accountName: str, /) -> tuple[_win32typing.PySID, str, int]: ...
def LookupAccountSid(systemName: str | None, sid: _win32typing.PySID, /) -> tuple[str, str, Incomplete]: ...
def GetBinarySid(SID: str, /) -> _win32typing.PySID: ...
def SetSecurityInfo(
    handle: int,
    ObjectType,
    SecurityInfo,
    Owner: _win32typing.PySID,
    Group: _win32typing.PySID,
    Dacl: _win32typing.PyACL,
    Sacl: _win32typing.PyACL,
    /,
) -> None: ...
def GetSecurityInfo(handle: int, ObjectType, SecurityInfo, /) -> _win32typing.PySECURITY_DESCRIPTOR: ...
def SetNamedSecurityInfo(
    ObjectName: str,
    ObjectType: int,
    SecurityInfo: int,
    Owner: _win32typing.PySID | None,
    Group: _win32typing.PySID | None,
    Dacl: _win32typing.PyACL | None,
    Sacl: _win32typing.PyACL | None,
    /,
) -> None: ...
def GetNamedSecurityInfo(ObjectName: str, ObjectType: int, SecurityInfo: int, /) -> _win32typing.PySECURITY_DESCRIPTOR: ...
def OpenProcessToken(processHandle, desiredAccess, /) -> int: ...
def LookupPrivilegeValue(systemName: str, privilegeName: str, /) -> int: ...

@overload
@deprecated("Support for passing two ints to create a 64-bit value is deprecated; pass a single int instead")
def LookupPrivilegeName(SystemName: str, luid: tuple[int, int], /) -> str: ...
@overload
def LookupPrivilegeName(SystemName: str, luid: int, /) -> str: ...

def LookupPrivilegeDisplayName(SystemName: str, Name: str, /) -> str: ...
def AdjustTokenPrivileges(
    TokenHandle: int, bDisableAllPrivileges, NewState: _win32typing.PyTOKEN_PRIVILEGES
) -> _win32typing.PyTOKEN_PRIVILEGES: ...
def AdjustTokenGroups(TokenHandle: int, ResetToDefault, NewState: _win32typing.PyTOKEN_GROUPS) -> _win32typing.PyTOKEN_GROUPS: ...
def GetTokenInformation(TokenHandle: int, TokenInformationClass, /): ...
def OpenThreadToken(handle: int, desiredAccess, openAsSelf, /): ...
def SetThreadToken(Thread: int, Token: int, /) -> None: ...
def GetFileSecurity(filename: str, info: int = ..., /) -> _win32typing.PySECURITY_DESCRIPTOR: ...
def SetFileSecurity(filename: str, info: int, security: _win32typing.PySECURITY_DESCRIPTOR, /) -> None: ...
def GetUserObjectSecurity(handle: int, info, /) -> _win32typing.PySECURITY_DESCRIPTOR: ...
def SetUserObjectSecurity(handle: int, info, security: _win32typing.PySECURITY_DESCRIPTOR, /) -> None: ...
def GetKernelObjectSecurity(handle: int, info, /) -> _win32typing.PySECURITY_DESCRIPTOR: ...
def SetKernelObjectSecurity(handle: int, info, security: _win32typing.PySECURITY_DESCRIPTOR, /) -> None: ...
def SetTokenInformation(TokenHandle: int, TokenInformationClass, TokenInformation, /) -> None: ...
def LsaOpenPolicy(system_name: str, access_mask, /) -> _win32typing.PyLSA_HANDLE: ...

GetPolicyHandle = LsaOpenPolicy

def LsaClose(PolicyHandle: int, /) -> None: ...
def LsaQueryInformationPolicy(PolicyHandle: _win32typing.PyLSA_HANDLE, InformationClass, /): ...
def LsaSetInformationPolicy(PolicyHandle: _win32typing.PyLSA_HANDLE, InformationClass, Information, /) -> None: ...
def LsaAddAccountRights(
    PolicyHandle: _win32typing.PyLSA_HANDLE, AccountSid: _win32typing.PySID, UserRights: tuple[Incomplete, ...]
) -> None: ...
def LsaRemoveAccountRights(
    PolicyHandle: _win32typing.PyLSA_HANDLE, AccountSid: _win32typing.PySID, AllRights, UserRights: tuple[Incomplete, ...]
) -> None: ...
def LsaEnumerateAccountRights(PolicyHandle: _win32typing.PyLSA_HANDLE, AccountSid: _win32typing.PySID, /) -> list[str]: ...
def LsaEnumerateAccountsWithUserRight(
    PolicyHandle: _win32typing.PyLSA_HANDLE, UserRight, /
) -> tuple[_win32typing.PySID, ...]: ...
def ConvertSidToStringSid(Sid: _win32typing.PySID, /) -> str: ...
def ConvertStringSidToSid(StringSid: str, /) -> _win32typing.PySID: ...
def ConvertSecurityDescriptorToStringSecurityDescriptor(
    SecurityDescriptor: _win32typing.PySECURITY_DESCRIPTOR, RequestedStringSDRevision, SecurityInformation, /
) -> str: ...
def ConvertStringSecurityDescriptorToSecurityDescriptor(
    StringSecurityDescriptor: str, StringSDRevision, /
) -> _win32typing.PySECURITY_DESCRIPTOR: ...
def LsaStorePrivateData(PolicyHandle: _win32typing.PyLSA_HANDLE, KeyName: str, PrivateData, /) -> None: ...
def LsaRetrievePrivateData(PolicyHandle: _win32typing.PyLSA_HANDLE, KeyName: str, /) -> str: ...
def LsaRegisterPolicyChangeNotification(InformationClass, NotificationEventHandle: int, /) -> None: ...
def LsaUnregisterPolicyChangeNotification(InformationClass, NotificationEventHandle: int, /) -> None: ...
def CryptEnumProviders() -> list[tuple[str, Incomplete]]: ...
def EnumerateSecurityPackages() -> tuple[Incomplete, ...]: ...
def AllocateLocallyUniqueId() -> None: ...
def ImpersonateSelf(ImpersonationLevel, /) -> None: ...
def DuplicateToken(ExistingTokenHandle: int, ImpersonationLevel, /) -> int: ...
def DuplicateTokenEx(
    ExistingToken: int,
    ImpersonationLevel,
    DesiredAccess,
    TokenType,
    TokenAttributes: _win32typing.PySECURITY_ATTRIBUTES | None = ...,
) -> int: ...
def CheckTokenMembership(TokenHandle: int, SidToCheck: _win32typing.PySID, /): ...
def CreateRestrictedToken(
    ExistingTokenHandle: int,
    Flags,
    SidsToDisable: tuple[_win32typing.PySID_AND_ATTRIBUTES, ...],
    PrivilegesToDelete: tuple[_win32typing.PyLUID_AND_ATTRIBUTES, ...],
    SidsToRestrict: tuple[_win32typing.PySID_AND_ATTRIBUTES, ...],
) -> int: ...
def LsaRegisterLogonProcess(LogonProcessName: str, /) -> _win32typing.PyLsaLogon_HANDLE: ...
def LsaConnectUntrusted() -> _win32typing.PyLsaLogon_HANDLE: ...
def LsaDeregisterLogonProcess(LsaHandle: _win32typing.PyLsaLogon_HANDLE, /) -> None: ...
def LsaLookupAuthenticationPackage(LsaHandle: _win32typing.PyLsaLogon_HANDLE, PackageName: str, /): ...
def LsaEnumerateLogonSessions() -> tuple[Incomplete, ...]: ...

@overload
@deprecated("Support for passing two ints to create a 64-bit value is deprecated; pass a single int instead")
def LsaGetLogonSessionData(LogonId: tuple[int, int], /) -> tuple[Incomplete, ...]: ...
@overload
def LsaGetLogonSessionData(LogonId: int, /) -> tuple[Incomplete, ...]: ...

@overload
@deprecated("Support for passing two ints to create a 64-bit value is deprecated; pass a single int instead")
def AcquireCredentialsHandle(
    Principal, Package, CredentialUse, LogonID: tuple[int, int], AuthData, /
) -> tuple[_win32typing.PyCredHandle, TimeType]: ...
@overload
def AcquireCredentialsHandle(
    Principal, Package, CredentialUse, LogonID: int | None, AuthData, /
) -> tuple[_win32typing.PyCredHandle, TimeType]: ...

def InitializeSecurityContext(
    Credential: _win32typing.PyCredHandle,
    Context: _win32typing.PyCtxtHandle,
    TargetName,
    ContextReq,
    TargetDataRep,
    pInput: _win32typing.PySecBufferDesc,
    NewContext: _win32typing.PyCtxtHandle,
    pOutput: _win32typing.PySecBufferDesc,
    /,
) -> tuple[Incomplete, Incomplete, TimeType]: ...
def AcceptSecurityContext(
    Credential: _win32typing.PyCredHandle,
    Context: _win32typing.PyCtxtHandle,
    pInput: _win32typing.PySecBufferDesc,
    ContextReq,
    TargetDataRep,
    NewContext: _win32typing.PyCtxtHandle,
    pOutput: _win32typing.PySecBufferDesc,
    /,
) -> tuple[Incomplete, Incomplete, Incomplete]: ...
def QuerySecurityPackageInfo(PackageName, /): ...

@overload
@deprecated("Support for passing two ints to create a 64-bit value is deprecated; pass a single int instead")
def LsaCallAuthenticationPackage(
    LsaHandle: _win32typing.PyLsaLogon_HANDLE, AuthenticationPackage, MessageType, ProtocolSubmitBuffer: tuple[int, int], /
) -> None: ...
@overload
def LsaCallAuthenticationPackage(
    LsaHandle: _win32typing.PyLsaLogon_HANDLE, AuthenticationPackage, MessageType, ProtocolSubmitBuffer, /
) -> None: ...

def TranslateName(accountName: str, accountNameFormat, accountNameFormat1, numChars=..., /) -> str: ...
def CreateWellKnownSid(WellKnownSidType, DomainSid: _win32typing.PySID | None = ..., /) -> _win32typing.PySID: ...
def MapGenericMask(AccessMask, GenericMapping: tuple[Incomplete, Incomplete, Incomplete, Incomplete], /): ...

TOKEN_ADJUST_DEFAULT: Final = 0x0080
TOKEN_ADJUST_GROUPS: Final = 0x0040
TOKEN_ADJUST_PRIVILEGES: Final = 0x0020
TOKEN_ALL_ACCESS: Final[int]
TOKEN_ASSIGN_PRIMARY: Final = 0x0001
TOKEN_DUPLICATE: Final = 0x0002
TOKEN_EXECUTE: Final = 0x00020000
TOKEN_IMPERSONATE: Final = 0x0004
TOKEN_QUERY: Final = 0x0008
TOKEN_QUERY_SOURCE: Final = 0x0010
TOKEN_READ: Final[int]
TOKEN_WRITE: Final[int]
SE_UNKNOWN_OBJECT_TYPE: Final = 0
SE_FILE_OBJECT: Final = 1
SE_SERVICE: Final = 2
SE_PRINTER: Final = 3
SE_REGISTRY_KEY: Final = 4
SE_LMSHARE: Final = 5
SE_KERNEL_OBJECT: Final = 6
SE_WINDOW_OBJECT: Final = 7
SE_DS_OBJECT: Final = 8
SE_DS_OBJECT_ALL: Final = 9
SE_PROVIDER_DEFINED_OBJECT: Final = 10
SE_WMIGUID_OBJECT: Final = 11
SE_REGISTRY_WOW64_32KEY: Final = 12
SE_GROUP_ENABLED: Final = 0x00000004
SE_GROUP_ENABLED_BY_DEFAULT: Final = 0x00000002
SE_GROUP_LOGON_ID: Final = 0xC0000000
SE_GROUP_MANDATORY: Final = 0x00000001
SE_GROUP_OWNER: Final = 0x00000008
SE_GROUP_RESOURCE: Final = 0x20000000
SE_GROUP_USE_FOR_DENY_ONLY: Final = 0x00000010
OWNER_SECURITY_INFORMATION: Final = 0x00000001
GROUP_SECURITY_INFORMATION: Final = 0x00000002
DACL_SECURITY_INFORMATION: Final = 0x00000004
SACL_SECURITY_INFORMATION: Final = 0x00000008
LABEL_SECURITY_INFORMATION: Final = 0x00000010
PROTECTED_DACL_SECURITY_INFORMATION: Final = 0x80000000
PROTECTED_SACL_SECURITY_INFORMATION: Final = 0x40000000
UNPROTECTED_DACL_SECURITY_INFORMATION: Final = 0x20000000
UNPROTECTED_SACL_SECURITY_INFORMATION: Final = 0x10000000
SidTypeUser: Final = 1
SidTypeGroup: Final = 2
SidTypeDomain: Final = 3
SidTypeAlias: Final = 4
SidTypeWellKnownGroup: Final = 5
SidTypeDeletedAccount: Final = 6
SidTypeInvalid: Final = 7
SidTypeUnknown: Final = 8
SidTypeComputer: Final = 9
TokenPrimary: Final = 1
TokenImpersonation: Final = 2
SecurityAnonymous: Final = 0
SecurityIdentification: Final = 1
SecurityImpersonation: Final = 2
SecurityDelegation: Final = 3
LOGON32_LOGON_BATCH: Final = 4
LOGON32_LOGON_INTERACTIVE: Final = 2
LOGON32_LOGON_SERVICE: Final = 5
LOGON32_LOGON_NETWORK: Final = 3
LOGON32_LOGON_UNLOCK: Final = 7
LOGON32_LOGON_NETWORK_CLEARTEXT: Final = 8
LOGON32_LOGON_NEW_CREDENTIALS: Final = 9
LOGON32_PROVIDER_DEFAULT: Final = 0
LOGON32_PROVIDER_WINNT40: Final = 2
LOGON32_PROVIDER_WINNT35: Final = 1
LOGON32_PROVIDER_WINNT50: Final = 3
SECURITY_NULL_SID_AUTHORITY: Final = 0
SECURITY_WORLD_SID_AUTHORITY: Final = 1
SECURITY_LOCAL_SID_AUTHORITY: Final = 2
SECURITY_CREATOR_SID_AUTHORITY: Final = 3
SECURITY_NON_UNIQUE_AUTHORITY: Final = 4
SECURITY_NT_AUTHORITY: Final = 5
SECURITY_RESOURCE_MANAGER_AUTHORITY: Final = 9
SE_DACL_AUTO_INHERITED: Final = 0x0400
SE_SACL_AUTO_INHERITED: Final = 0x0800
SE_DACL_PROTECTED: Final = 0x1000
SE_SACL_PROTECTED: Final = 0x2000
SE_DACL_DEFAULTED: Final = 0x0008
SE_DACL_PRESENT: Final = 0x0004
SE_GROUP_DEFAULTED: Final = 0x0002
SE_OWNER_DEFAULTED: Final = 0x0001
SE_SACL_PRESENT: Final = 0x0010
SE_SELF_RELATIVE: Final = 0x8000
SE_SACL_DEFAULTED: Final = 0x0020
ACL_REVISION: Final = 2
ACL_REVISION_DS: Final = 4
ACCESS_ALLOWED_ACE_TYPE: Final = 0x0
ACCESS_ALLOWED_OBJECT_ACE_TYPE: Final = 0x5
ACCESS_DENIED_ACE_TYPE: Final = 0x1
ACCESS_DENIED_OBJECT_ACE_TYPE: Final = 0x6
SYSTEM_AUDIT_ACE_TYPE: Final = 0x2
SYSTEM_AUDIT_OBJECT_ACE_TYPE: Final = 0x7
POLICY_VIEW_LOCAL_INFORMATION: Final = 0x00000001
POLICY_VIEW_AUDIT_INFORMATION: Final = 0x00000002
POLICY_GET_PRIVATE_INFORMATION: Final = 0x00000004
POLICY_TRUST_ADMIN: Final = 0x00000008
POLICY_CREATE_ACCOUNT: Final = 0x00000010
POLICY_CREATE_SECRET: Final = 0x00000020
POLICY_CREATE_PRIVILEGE: Final = 0x00000040
POLICY_SET_DEFAULT_QUOTA_LIMITS: Final = 0x00000080
POLICY_SET_AUDIT_REQUIREMENTS: Final = 0x00000100
POLICY_AUDIT_LOG_ADMIN: Final = 0x00000200
POLICY_SERVER_ADMIN: Final = 0x00000400
POLICY_LOOKUP_NAMES: Final = 0x00000800
POLICY_NOTIFICATION: Final = 0x00001000
POLICY_ALL_ACCESS: Final[int]
POLICY_READ: Final[int]
POLICY_WRITE: Final[int]
POLICY_EXECUTE: Final[int]
PolicyAuditLogInformation: Final = 1
PolicyAuditEventsInformation: Final = 2
PolicyPrimaryDomainInformation: Final = 3
PolicyPdAccountInformation: Final = 4
PolicyAccountDomainInformation: Final = 5
PolicyLsaServerRoleInformation: Final = 6
PolicyReplicaSourceInformation: Final = 7
PolicyDefaultQuotaInformation: Final = 8
PolicyModificationInformation: Final = 9
PolicyAuditFullSetInformation: Final = 10
PolicyAuditFullQueryInformation: Final = 11
PolicyDnsDomainInformation: Final = 12
AuditCategorySystem: Final = 0
AuditCategoryLogon: Final = 1
AuditCategoryObjectAccess: Final = 2
AuditCategoryPrivilegeUse: Final = 3
AuditCategoryDetailedTracking: Final = 4
AuditCategoryPolicyChange: Final = 5
AuditCategoryAccountManagement: Final = 6
AuditCategoryDirectoryServiceAccess: Final = 7
AuditCategoryAccountLogon: Final = 8
POLICY_AUDIT_EVENT_UNCHANGED: Final = 0x00000000
POLICY_AUDIT_EVENT_SUCCESS: Final = 0x00000001
POLICY_AUDIT_EVENT_FAILURE: Final = 0x00000002
POLICY_AUDIT_EVENT_NONE: Final = 0x00000004
PolicyServerRoleBackup: Final = 2
PolicyServerRolePrimary: Final = 3
PolicyServerEnabled: Final = 2
PolicyServerDisabled: Final = 3
PolicyNotifyAuditEventsInformation: Final = 1
PolicyNotifyAccountDomainInformation: Final = 2
PolicyNotifyServerRoleInformation: Final = 3
PolicyNotifyDnsDomainInformation: Final = 4
PolicyNotifyDomainEfsInformation: Final = 5
PolicyNotifyDomainKerberosTicketInformation: Final = 6
PolicyNotifyMachineAccountPasswordInformation: Final = 7
TrustedDomainNameInformation: Final = 1
TrustedControllersInformation: Final = 2
TrustedPosixOffsetInformation: Final = 3
TrustedPasswordInformation: Final = 4
TrustedDomainInformationBasic: Final = 5
TrustedDomainInformationEx: Final = 6
TrustedDomainAuthInformation: Final = 7
TrustedDomainFullInformation: Final = 8
TrustedDomainAuthInformationInternal: Final = 9
TrustedDomainFullInformationInternal: Final = 10
TrustedDomainInformationEx2Internal: Final = 11
TrustedDomainFullInformation2Internal: Final = 12
CONTAINER_INHERIT_ACE: Final = 2
FAILED_ACCESS_ACE_FLAG: Final = 0x80
INHERIT_ONLY_ACE: Final = 8
INHERITED_ACE: Final = 16
NO_PROPAGATE_INHERIT_ACE: Final = 4
OBJECT_INHERIT_ACE: Final = 1
SUCCESSFUL_ACCESS_ACE_FLAG: Final = 0x40
NO_INHERITANCE: Final = 0x0
SUB_CONTAINERS_AND_OBJECTS_INHERIT: Final = 0x3
SUB_CONTAINERS_ONLY_INHERIT: Final = 0x2
SUB_OBJECTS_ONLY_INHERIT: Final = 0x1
NOT_USED_ACCESS: Final = 0
GRANT_ACCESS: Final = 1
SET_ACCESS: Final = 2
DENY_ACCESS: Final = 3
REVOKE_ACCESS: Final = 4
SET_AUDIT_SUCCESS: Final = 5
SET_AUDIT_FAILURE: Final = 6
TRUSTEE_IS_SID: Final = 0
TRUSTEE_IS_NAME: Final = 1
TRUSTEE_BAD_FORM: Final = 2
TRUSTEE_IS_OBJECTS_AND_SID: Final = 3
TRUSTEE_IS_OBJECTS_AND_NAME: Final = 4
TRUSTEE_IS_UNKNOWN: Final = 0
TRUSTEE_IS_USER: Final = 1
TRUSTEE_IS_GROUP: Final = 2
TRUSTEE_IS_DOMAIN: Final = 3
TRUSTEE_IS_ALIAS: Final = 4
TRUSTEE_IS_WELL_KNOWN_GROUP: Final = 5
TRUSTEE_IS_DELETED: Final = 6
TRUSTEE_IS_INVALID: Final = 7
TRUSTEE_IS_COMPUTER: Final = 8
SE_PRIVILEGE_ENABLED_BY_DEFAULT: Final = 0x00000001
SE_PRIVILEGE_ENABLED: Final = 0x00000002
SE_PRIVILEGE_REMOVED: Final = 0x00000004
SE_PRIVILEGE_USED_FOR_ACCESS: Final = 0x80000000
STYPE_DISKTREE: Final = 0
STYPE_PRINTQ: Final = 1
STYPE_DEVICE: Final = 2
STYPE_IPC: Final = 3
STYPE_TEMPORARY: Final = 0x40000000
STYPE_SPECIAL: Final = 0x80000000
SDDL_REVISION_1: Final = 1
SECPKG_FLAG_INTEGRITY: Final = 0x1
SECPKG_FLAG_PRIVACY: Final = 0x2
SECPKG_FLAG_TOKEN_ONLY: Final = 0x4
SECPKG_FLAG_DATAGRAM: Final = 0x8
SECPKG_FLAG_CONNECTION: Final = 0x10
SECPKG_FLAG_MULTI_REQUIRED: Final = 0x20
SECPKG_FLAG_CLIENT_ONLY: Final = 0x40
SECPKG_FLAG_EXTENDED_ERROR: Final = 0x80
SECPKG_FLAG_IMPERSONATION: Final = 0x100
SECPKG_FLAG_ACCEPT_WIN32_NAME: Final = 0x200
SECPKG_FLAG_STREAM: Final = 0x400
SECPKG_CRED_INBOUND: Final = 0x00000001
SECPKG_CRED_OUTBOUND: Final = 0x00000002
SECPKG_CRED_BOTH: Final = 0x00000003
DISABLE_MAX_PRIVILEGE: Final = 0x1
SANDBOX_INERT: Final = 0x2
DS_SPN_DNS_HOST: Final = 0
DS_SPN_DN_HOST: Final = 1
DS_SPN_NB_HOST: Final = 2
DS_SPN_DOMAIN: Final = 3
DS_SPN_NB_DOMAIN: Final = 4
DS_SPN_SERVICE: Final = 5
DS_SPN_ADD_SPN_OP: Final = 0x00000000
DS_SPN_REPLACE_SPN_OP: Final = 0x00000001
DS_SPN_DELETE_SPN_OP: Final = 0x00000002
SE_CREATE_TOKEN_NAME: Final = "SeCreateTokenPrivilege"
SE_ASSIGNPRIMARYTOKEN_NAME: Final = "SeAssignPrimaryTokenPrivilege"
SE_LOCK_MEMORY_NAME: Final = "SeLockMemoryPrivilege"
SE_INCREASE_QUOTA_NAME: Final = "SeIncreaseQuotaPrivilege"
SE_UNSOLICITED_INPUT_NAME: Final = "SeUnsolicitedInputPrivilege"
SE_MACHINE_ACCOUNT_NAME: Final = "SeMachineAccountPrivilege"
SE_TCB_NAME: Final = "SeTcbPrivilege"
SE_SECURITY_NAME: Final = "SeSecurityPrivilege"
SE_TAKE_OWNERSHIP_NAME: Final = "SeTakeOwnershipPrivilege"
SE_LOAD_DRIVER_NAME: Final = "SeLoadDriverPrivilege"
SE_SYSTEM_PROFILE_NAME: Final = "SeSystemProfilePrivilege"
SE_SYSTEMTIME_NAME: Final = "SeSystemtimePrivilege"
SE_PROF_SINGLE_PROCESS_NAME: Final = "SeProfileSingleProcessPrivilege"
SE_INC_BASE_PRIORITY_NAME: Final = "SeIncreaseBasePriorityPrivilege"
SE_CREATE_PAGEFILE_NAME: Final = "SeCreatePagefilePrivilege"
SE_CREATE_PERMANENT_NAME: Final = "SeCreatePermanentPrivilege"
SE_BACKUP_NAME: Final = "SeBackupPrivilege"
SE_RESTORE_NAME: Final = "SeRestorePrivilege"
SE_SHUTDOWN_NAME: Final = "SeShutdownPrivilege"
SE_DEBUG_NAME: Final = "SeDebugPrivilege"
SE_AUDIT_NAME: Final = "SeAuditPrivilege"
SE_SYSTEM_ENVIRONMENT_NAME: Final = "SeSystemEnvironmentPrivilege"
SE_CHANGE_NOTIFY_NAME: Final = "SeChangeNotifyPrivilege"
SE_REMOTE_SHUTDOWN_NAME: Final = "SeRemoteShutdownPrivilege"
SE_UNDOCK_NAME: Final = "SeUndockPrivilege"
SE_SYNC_AGENT_NAME: Final = "SeSyncAgentPrivilege"
SE_ENABLE_DELEGATION_NAME: Final = "SeEnableDelegationPrivilege"
SE_MANAGE_VOLUME_NAME: Final = "SeManageVolumePrivilege"
SE_INTERACTIVE_LOGON_NAME: Final = "SeInteractiveLogonRight"
SE_NETWORK_LOGON_NAME: Final = "SeNetworkLogonRight"
SE_BATCH_LOGON_NAME: Final = "SeBatchLogonRight"
SE_SERVICE_LOGON_NAME: Final = "SeServiceLogonRight"
SE_DENY_INTERACTIVE_LOGON_NAME: Final = "SeDenyInteractiveLogonRight"
SE_DENY_NETWORK_LOGON_NAME: Final = "SeDenyNetworkLogonRight"
SE_DENY_BATCH_LOGON_NAME: Final = "SeDenyBatchLogonRight"
SE_DENY_SERVICE_LOGON_NAME: Final = "SeDenyServiceLogonRight"
SE_REMOTE_INTERACTIVE_LOGON_NAME: Final = "SeRemoteInteractiveLogonRight"
SE_DENY_REMOTE_INTERACTIVE_LOGON_NAME: Final = "SeDenyRemoteInteractiveLogonRight"
SE_IMPERSONATE_NAME: Final = "SeImpersonatePrivilege"
SE_CREATE_GLOBAL_NAME: Final = "SeCreateGlobalPrivilege"
SE_TRUSTED_CREDMAN_ACCESS_NAME: Final = "SeTrustedCredManAccessPrivilege"
SE_RELABEL_NAME: Final = "SeRelabelPrivilege"
SE_INC_WORKING_SET_NAME: Final = "SeIncreaseWorkingSetPrivilege"
SE_TIME_ZONE_NAME: Final = "SeTimeZonePrivilege"
SE_CREATE_SYMBOLIC_LINK_NAME: Final = "SeCreateSymbolicLinkPrivilege"
MSV1_0_PACKAGE_NAME: Final[bytes]
MICROSOFT_KERBEROS_NAME_A: Final[bytes]
TokenUser: Final = 1
TokenGroups: Final = 2
TokenPrivileges: Final = 3
TokenOwner: Final = 4
TokenPrimaryGroup: Final = 5
TokenDefaultDacl: Final = 6
TokenSource: Final = 7
TokenType: Final = 8
TokenImpersonationLevel: Final = 9
TokenStatistics: Final = 10
TokenRestrictedSids: Final = 11
TokenSessionId: Final = 12
TokenGroupsAndPrivileges: Final = 13
TokenSessionReference: Final = 14
TokenSandBoxInert: Final = 15
TokenAuditPolicy: Final = 16
TokenOrigin: Final = 17
TokenElevationType: Final = 18
TokenLinkedToken: Final = 19
TokenElevation: Final = 20
TokenHasRestrictions: Final = 21
TokenAccessInformation: Final = 22
TokenVirtualizationAllowed: Final = 23
TokenVirtualizationEnabled: Final = 24
TokenIntegrityLevel: Final = 25
TokenUIAccess: Final = 26
TokenMandatoryPolicy: Final = 27
TokenLogonSid: Final = 28
TokenElevationTypeDefault: Final = 1
TokenElevationTypeFull: Final = 2
TokenElevationTypeLimited: Final = 3
TOKEN_MANDATORY_POLICY_OFF: Final = 0x0
TOKEN_MANDATORY_POLICY_NO_WRITE_UP: Final = 0x1
TOKEN_MANDATORY_POLICY_NEW_PROCESS_MIN: Final = 0x2
TOKEN_MANDATORY_POLICY_VALID_MASK: Final = 0x3
SE_GROUP_INTEGRITY: Final = 0x00000020
SE_GROUP_INTEGRITY_ENABLED: Final = 0x00000040
SYSTEM_MANDATORY_LABEL_NO_WRITE_UP: Final = 0x1
SYSTEM_MANDATORY_LABEL_NO_READ_UP: Final = 0x2
SYSTEM_MANDATORY_LABEL_NO_EXECUTE_UP: Final = 0x4
SYSTEM_MANDATORY_LABEL_VALID_MASK: Final[int]
WinNullSid: Final = 0
WinWorldSid: Final = 1
WinLocalSid: Final = 2
WinCreatorOwnerSid: Final = 3
WinCreatorGroupSid: Final = 4
WinCreatorOwnerServerSid: Final = 5
WinCreatorGroupServerSid: Final = 6
WinNtAuthoritySid: Final = 7
WinDialupSid: Final = 8
WinNetworkSid: Final = 9
WinBatchSid: Final = 10
WinInteractiveSid: Final = 11
WinServiceSid: Final = 12
WinAnonymousSid: Final = 13
WinProxySid: Final = 14
WinEnterpriseControllersSid: Final = 15
WinSelfSid: Final = 16
WinAuthenticatedUserSid: Final = 17
WinRestrictedCodeSid: Final = 18
WinTerminalServerSid: Final = 19
WinRemoteLogonIdSid: Final = 20
WinLogonIdsSid: Final = 21
WinLocalSystemSid: Final = 22
WinLocalServiceSid: Final = 23
WinNetworkServiceSid: Final = 24
WinBuiltinDomainSid: Final = 25
WinBuiltinAdministratorsSid: Final = 26
WinBuiltinUsersSid: Final = 27
WinBuiltinGuestsSid: Final = 28
WinBuiltinPowerUsersSid: Final = 29
WinBuiltinAccountOperatorsSid: Final = 30
WinBuiltinSystemOperatorsSid: Final = 31
WinBuiltinPrintOperatorsSid: Final = 32
WinBuiltinBackupOperatorsSid: Final = 33
WinBuiltinReplicatorSid: Final = 34
WinBuiltinPreWindows2000CompatibleAccessSid: Final = 35
WinBuiltinRemoteDesktopUsersSid: Final = 36
WinBuiltinNetworkConfigurationOperatorsSid: Final = 37
WinAccountAdministratorSid: Final = 38
WinAccountGuestSid: Final = 39
WinAccountKrbtgtSid: Final = 40
WinAccountDomainAdminsSid: Final = 41
WinAccountDomainUsersSid: Final = 42
WinAccountDomainGuestsSid: Final = 43
WinAccountComputersSid: Final = 44
WinAccountControllersSid: Final = 45
WinAccountCertAdminsSid: Final = 46
WinAccountSchemaAdminsSid: Final = 47
WinAccountEnterpriseAdminsSid: Final = 48
WinAccountPolicyAdminsSid: Final = 49
WinAccountRasAndIasServersSid: Final = 50
WinNTLMAuthenticationSid: Final = 51
WinDigestAuthenticationSid: Final = 52
WinSChannelAuthenticationSid: Final = 53
WinThisOrganizationSid: Final = 54
WinOtherOrganizationSid: Final = 55
WinBuiltinIncomingForestTrustBuildersSid: Final = 56
WinBuiltinPerfMonitoringUsersSid: Final = 57
WinBuiltinPerfLoggingUsersSid: Final = 58
WinBuiltinAuthorizationAccessSid: Final = 59
WinBuiltinTerminalServerLicenseServersSid: Final = 60
WinBuiltinDCOMUsersSid: Final = 61
WinBuiltinIUsersSid: Final = 62
WinIUserSid: Final = 63
WinBuiltinCryptoOperatorsSid: Final = 64
WinUntrustedLabelSid: Final = 65
WinLowLabelSid: Final = 66
WinMediumLabelSid: Final = 67
WinHighLabelSid: Final = 68
WinSystemLabelSid: Final = 69
WinWriteRestrictedCodeSid: Final = 70
WinCreatorOwnerRightsSid: Final = 71
WinCacheablePrincipalsGroupSid: Final = 72
WinNonCacheablePrincipalsGroupSid: Final = 73
WinEnterpriseReadonlyControllersSid: Final = 74
WinAccountReadonlyControllersSid: Final = 75
WinBuiltinEventLogReadersGroup: Final = 76
UNICODE: Final = 1

# old names, these should not be used
SecBufferType = _win32typing.PySecBuffer
SecBufferDescType = _win32typing.PySecBufferDesc
CtxtHandleType = _win32typing.PyCtxtHandle
CredHandleType = _win32typing.PyCredHandle
# aliases with correct naming conventions
PySecBufferType = _win32typing.PySecBuffer
PySecBufferDescType = _win32typing.PySecBufferDesc
PyCtxtHandleType = _win32typing.PyCtxtHandle
PyCredHandleType = _win32typing.PyCredHandle
