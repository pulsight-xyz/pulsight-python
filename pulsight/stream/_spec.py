from __future__ import annotations

import dataclasses
import math
import re
import typing
from typing import Any, Dict, List, NewType, Tuple, Type, TypeVar, Union

from ._errors import PayloadDecodeError

CurveAmount = NewType("CurveAmount", int)

T = TypeVar("T")

_DIGITS = re.compile(r"[0-9]+")
_NONE = type(None)

Spec = Tuple[Any, ...]


class _Object:
    __slots__ = ("cls", "fields")

    def __init__(self, cls: type, fields: List[Tuple[str, str, Spec, bool]]) -> None:
        self.cls = cls
        self.fields = fields


_compiled: Dict[type, Spec] = {}


def json_field(key: str = "", *, optional: bool = False, nullable: bool = False) -> Any:
    metadata: Dict[str, Any] = {"optional": optional, "nullable": nullable}
    if key:
        metadata["json"] = key
    return dataclasses.field(metadata=metadata)


def absent() -> Any:
    return json_field(optional=True)


def absent_or_null() -> Any:
    return json_field(optional=True, nullable=True)


def spec_of(cls: type) -> Spec:
    spec = _compiled.get(cls)
    if spec is None:
        hints = typing.get_type_hints(cls)
        fields = []
        for f in dataclasses.fields(cls):
            field_spec = _spec_of_type(hints[f.name])
            optional = bool(f.metadata.get("optional"))
            if optional and not f.metadata.get("nullable") and field_spec[0] == "null":
                field_spec = field_spec[1]
            fields.append((f.name, f.metadata.get("json", f.name), field_spec, optional))
        spec = ("obj", _Object(cls, fields))
        _compiled[cls] = spec
    return spec


def _spec_of_type(tp: Any) -> Spec:
    if tp is CurveAmount:
        return ("curve",)
    if tp is str:
        return ("str",)
    if tp is bool:
        return ("bool",)
    if tp is int:
        return ("int",)
    if tp is float:
        return ("float",)
    origin = typing.get_origin(tp)
    args = typing.get_args(tp)
    if origin is Union and len(args) == 2 and _NONE in args:
        inner = args[0] if args[1] is _NONE else args[1]
        return ("null", _spec_of_type(inner))
    if origin is list:
        return ("list", _spec_of_type(args[0]))
    if origin is dict and args[0] is str:
        return ("map", _spec_of_type(args[1]))
    if dataclasses.is_dataclass(tp):
        return spec_of(tp)
    raise TypeError(f"no wire spec for {tp!r}")


def decode_as(cls: Type[T], value: Any, path: str) -> T:
    return decode(spec_of(cls), value, path)


def decode(spec: Spec, v: Any, path: str) -> Any:
    kind = spec[0]
    if kind == "obj":
        if type(v) is not dict:
            raise PayloadDecodeError(path, "is not an object")
        target: _Object = spec[1]
        values = {}
        for attr, key, field_spec, optional in target.fields:
            if key in v:
                values[attr] = decode(field_spec, v[key], f"{path}.{key}")
            elif optional:
                values[attr] = None
            else:
                raise PayloadDecodeError(f"{path}.{key}", "is missing")
        return target.cls(**values)
    if kind == "null":
        return None if v is None else decode(spec[1], v, path)
    if kind == "str":
        if type(v) is not str:
            raise PayloadDecodeError(path, "is not a string")
        return v
    if kind == "int":
        if type(v) is not int:
            raise PayloadDecodeError(path, "is not an integer")
        return v
    if kind == "float":
        return _decode_float(v, path)
    if kind == "bool":
        if type(v) is not bool:
            raise PayloadDecodeError(path, "is not a boolean")
        return v
    if kind == "curve":
        if type(v) is not str or _DIGITS.fullmatch(v) is None:
            raise PayloadDecodeError(path, "is not a decimal string of digits")
        try:
            return CurveAmount(int(v))
        except ValueError:
            raise PayloadDecodeError(path, "has more digits than this interpreter converts") from None
    if kind == "list":
        if type(v) is not list:
            raise PayloadDecodeError(path, "is not an array")
        inner = spec[1]
        return [decode(inner, item, f"{path}[{i}]") for i, item in enumerate(v)]
    if kind == "map":
        if type(v) is not dict:
            raise PayloadDecodeError(path, "is not an object")
        inner = spec[1]
        return {key: decode(inner, item, f"{path}.{key}") for key, item in v.items()}
    raise TypeError(f"unknown spec {kind!r}")


def _decode_float(v: Any, path: str) -> float:
    if type(v) is float:
        if not math.isfinite(v):
            raise PayloadDecodeError(path, "is past the numbers a double holds")
        return v
    if type(v) is int:
        try:
            return float(v)
        except OverflowError:
            raise PayloadDecodeError(path, "is past the numbers a double holds") from None
    raise PayloadDecodeError(path, "is not a number")


def encode(spec: Spec, v: Any) -> Any:
    kind = spec[0]
    if kind == "obj":
        out = {}
        for attr, key, field_spec, optional in spec[1].fields:
            value = getattr(v, attr)
            if value is None and optional and field_spec[0] != "null":
                continue
            out[key] = encode(field_spec, value)
        return out
    if kind == "null":
        return None if v is None else encode(spec[1], v)
    if kind == "curve":
        return str(int(v))
    if kind == "list":
        return [encode(spec[1], item) for item in v]
    if kind == "map":
        return {key: encode(spec[1], item) for key, item in v.items()}
    return v
