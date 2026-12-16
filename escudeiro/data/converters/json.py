from typing import Any

from escudeiro.misc import jsonx

from .utils import asdict, fromdict


def asjson(
    obj: Any,
    *,
    by_alias: bool = True,
) -> str:
    if not hasattr(obj, "__squire_attrs__"):
        raise TypeError("Unable to parse classes not defined with `define`")

    return jsonx.dumps(asdict(obj, by_alias=by_alias))


def fromjson[T](
    into: type[T],
    json_str: str,
) -> T:
    val = jsonx.loads(json_str)
    return fromdict(into, val)
