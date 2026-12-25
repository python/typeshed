from __future__ import annotations

from io import BytesIO

import pycurl

# Constants are available on the instances, see https://pycurl.github.io/docs/latest/quickstart.html
c = pycurl.Curl()
c.setopt(c.URL, "https://example.com")
c.setopt(c.WRITEDATA, BytesIO())
c.getinfo(c.RESPONSE_CODE)

# Instances accept arbitrary attributes, see https://pycurl.github.io/docs/latest/callbacks.html
c.exception = None

multi = pycurl.CurlMulti(close_handles=True)
multi.setopt(multi.M_MAXCONNECTS, 2)
multi.handles = [c]
pycurl.CurlMulti(True)  # type: ignore

share = pycurl.CurlShare(detach_on_close=False)
share.setopt(share.SH_SHARE, share.LOCK_DATA_DNS)
share.name = "dns"
pycurl.CurlShare(True)  # type: ignore


# Subclasses can define an `__init__` with any signature.
class MyMulti(pycurl.CurlMulti):
    def __init__(self, x: int) -> None:
        self.x = x


class MyShare(pycurl.CurlShare):
    def __init__(self, x: int) -> None:
        self.x = x


MyMulti(3)
MyShare(3)
