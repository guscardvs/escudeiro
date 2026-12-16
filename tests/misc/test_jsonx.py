import datetime
import io
import uuid

import pytest

from escudeiro.misc import jsonx


def test_dumps_is_compact_and_keeps_non_ascii():
    assert jsonx.dumps({"a": [1, 2], "b": "ç"}) == '{"a":[1,2],"b":"ç"}'


def test_dumps_indent():
    assert jsonx.dumps({"a": 1}, indent=True) == '{\n  "a": 1\n}'


def test_dumps_native_types():
    uid = uuid.UUID(int=1)
    dt = datetime.datetime(2024, 1, 2, 3, 4, 5)
    assert jsonx.loads(jsonx.dumps({"u": uid, "d": dt})) == {
        "u": str(uid),
        "d": "2024-01-02T03:04:05",
    }


def test_dumps_default_hook():
    class Custom:
        pass

    assert jsonx.dumps({"c": Custom()}, default=lambda _: "custom") == (
        '{"c":"custom"}'
    )
    with pytest.raises(TypeError):
        _ = jsonx.dumps({"c": Custom()})


def test_dumps_non_str_keys_are_stringified():
    # orjson raised TypeError here unless OPT_NON_STR_KEYS was set
    assert jsonx.dumps({1: "a", 2.5: "b"}) == '{"1":"a","2.5":"b"}'


def test_loads_accepts_str_and_bytes():
    assert jsonx.loads('{"a":1}') == jsonx.loads(b'{"a":1}') == {"a": 1}


def test_loads_invalid_is_value_error():
    with pytest.raises(ValueError):
        jsonx.loads("{not json")


def test_dump_load_roundtrip_binary_file():
    buf = io.BytesIO()
    jsonx.dump({"x": 42}, buf, indent=True)
    _ = buf.seek(0)
    assert jsonx.load(buf) == {"x": 42}
