from __future__ import annotations

from webob.multidict import MultiDict
from webob.response import Response

str_dict = MultiDict(a=1)
str_dict.update({"b": 2})
str_dict.update({"b": 2}, c=3)
str_dict.update(str_dict)
str_dict.update([("b", 2)], c=3)
str_dict.update({"b": "2"})  # type: ignore

int_dict: MultiDict[int, str] = MultiDict()
int_dict.update({1: "a"})
int_dict.update([(1, "a")])
int_dict.update({"a": "a"})  # type: ignore

Response().headers.update({"X-Frame-Options": "DENY"})
