# run() and runu() keep **kwargs unannotated (flake8-pyi Y065), which strict pyright reports on import.
# pyright: reportUnknownVariableType=false
from __future__ import annotations

from typing_extensions import assert_type

from pexpect import run, runu

# run() returns bytes unless an encoding is given
assert_type(run("ls"), bytes)
assert_type(run("ls", encoding="utf-8"), str)

# withexitstatus=True adds the exit status, which is None when a signal killed the child
assert_type(run("ls", withexitstatus=True), tuple[bytes, int | None])
assert_type(run("ls", withexitstatus=True, encoding="utf-8"), tuple[str, int | None])


def flag() -> bool:
    return True


assert_type(run("ls", withexitstatus=flag()), bytes | str | tuple[bytes | str, int | None])

# runu() always decodes
assert_type(runu("ls"), str)
assert_type(runu("ls", withexitstatus=True), tuple[str, int | None])

# events may answer with text or with a callback; extra_args is passed to callbacks
run("ftp example.com", events={"(?i)password": "secret\n"})
run("ftp example.com", events=[("(?i)password", lambda d: "secret\n")])
run("ftp example.com", events={"ftp> ": lambda d: True}, extra_args=["a", "b"])
