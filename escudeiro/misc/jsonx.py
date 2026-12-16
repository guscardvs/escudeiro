"""Small wrapper module around msgspec to have a similar interface to builtins.json"""

from collections.abc import Callable
from typing import Any, BinaryIO, TextIO

import msgspec.json


def loads(s: str | bytes | bytearray | memoryview) -> Any:
    try:
        return msgspec.json.decode(s)
    except msgspec.DecodeError as err:
        # DecodeError only subclasses ValueError on newer msgspec releases
        raise ValueError(str(err)) from err


def _encode(
    val: Any,
    default: Callable[[Any], Any] | None,
    indent: bool,
) -> bytes:
    buf = msgspec.json.encode(val, enc_hook=default)
    return msgspec.json.format(buf, indent=2) if indent else buf


def dumps(
    val: Any,
    *,
    default: Callable[[Any], Any] | None = None,
    indent: bool = False,
) -> str:
    return _encode(val, default, indent).decode("utf-8")


def load(fdes: BinaryIO | TextIO) -> Any:
    return loads(fdes.read())


def dump(
    obj: Any,
    fdes: BinaryIO,
    *,
    default: Callable[[Any], Any] | None = None,
    indent: bool = False,
) -> None:
    _ = fdes.write(_encode(obj, default, indent))
