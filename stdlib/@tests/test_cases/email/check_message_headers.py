import sys
from email.headerregistry import (
    AddressHeader,
    ContentDispositionHeader,
    ContentTransferEncodingHeader,
    ContentTypeHeader,
    DateHeader,
    MessageIDHeader,
    MIMEVersionHeader,
    SingleAddressHeader,
    UniqueAddressHeader,
    UniqueDateHeader,
    UniqueSingleAddressHeader,
    UniqueUnstructuredHeader,
    UnstructuredHeader,
)
from email.message import EmailMessage
from typing_extensions import assert_type

if sys.version_info >= (3, 13):
    from email.headerregistry import ReferencesHeader

msg = EmailMessage()

assert_type(msg["subject"], UniqueUnstructuredHeader | None)
assert_type(msg["Subject"], UniqueUnstructuredHeader | None)
assert_type(msg.get("subject"), UniqueUnstructuredHeader | None)
assert_type(msg.get("Subject", ""), UniqueUnstructuredHeader | str)
assert_type(msg.get_all("subject"), list[UniqueUnstructuredHeader] | None)
assert_type(msg.get_all("Subject", ()), list[UniqueUnstructuredHeader] | tuple[()])

assert_type(msg["date"], UniqueDateHeader | None)
assert_type(msg["Date"], UniqueDateHeader | None)
assert_type(msg["orig-date"], UniqueDateHeader | None)
assert_type(msg["resent-date"], DateHeader | None)

assert_type(msg["sender"], UniqueSingleAddressHeader | None)
assert_type(msg["resent-sender"], SingleAddressHeader | None)
assert_type(msg["to"], UniqueAddressHeader | None)
assert_type(msg["To"], UniqueAddressHeader | None)
assert_type(msg["cc"], UniqueAddressHeader | None)
assert_type(msg["bcc"], UniqueAddressHeader | None)
assert_type(msg["from"], UniqueAddressHeader | None)
assert_type(msg["reply-to"], UniqueAddressHeader | None)
assert_type(msg["resent-to"], AddressHeader | None)
assert_type(msg["resent-cc"], AddressHeader | None)
assert_type(msg["resent-bcc"], AddressHeader | None)
assert_type(msg["resent-from"], AddressHeader | None)

assert_type(msg["mime-version"], MIMEVersionHeader | None)
assert_type(msg["content-type"], ContentTypeHeader | None)
assert_type(msg["content-disposition"], ContentDispositionHeader | None)
assert_type(msg["content-transfer-encoding"], ContentTransferEncodingHeader | None)
assert_type(msg["message-id"], MessageIDHeader | None)

if sys.version_info >= (3, 13):
    assert_type(msg["in-reply-to"], ReferencesHeader | None)
    assert_type(msg["references"], ReferencesHeader | None)
else:
    assert_type(msg["in-reply-to"], UnstructuredHeader | None)
    assert_type(msg["references"], UnstructuredHeader | None)
