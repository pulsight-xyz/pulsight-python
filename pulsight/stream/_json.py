from __future__ import annotations

import json
from typing import Any, Dict, Optional, Tuple

Member = Tuple[Any, int, int]

_WHITESPACE = " \t\n\r"


def _refuse_constant(name: str) -> Any:
    raise ValueError(f"{name} is not JSON")


_DECODER = json.JSONDecoder(parse_constant=_refuse_constant)


def _skip(text: str, i: int) -> int:
    n = len(text)
    while i < n and text[i] in _WHITESPACE:
        i += 1
    return i


def _value(text: str, i: int) -> Tuple[Any, int]:
    if i >= len(text):
        raise ValueError("the text ends inside an object")
    return _DECODER.raw_decode(text, i)


def parse_members(text: str) -> Optional[Dict[str, Member]]:
    i = _skip(text, 0)
    if text[i : i + 1] != "{":
        return None
    members: Dict[str, Member] = {}
    i = _skip(text, i + 1)
    if text[i : i + 1] == "}":
        i += 1
    else:
        while True:
            if text[i : i + 1] != '"':
                raise ValueError("an object key is not a string")
            key, i = _value(text, i)
            i = _skip(text, i)
            if text[i : i + 1] != ":":
                raise ValueError("an object key is not followed by a colon")
            start = _skip(text, i + 1)
            value, end = _value(text, start)
            members[key] = (value, start, end)
            i = _skip(text, end)
            separator = text[i : i + 1]
            if separator == ",":
                i = _skip(text, i + 1)
                continue
            if separator == "}":
                i += 1
                break
            raise ValueError("an object member is not followed by a comma or a brace")
    if _skip(text, i) != len(text):
        raise ValueError("the text goes on past the object")
    return members


def dumps(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
