from __future__ import annotations

import operator
from collections.abc import Callable
from typing import Any

from ._base import _Placeholder


class _String(_Placeholder):
    """String placeholder supporting operators and string methods."""

    __slots__ = ()

    _name = "S"
    _method_types = (str,)

    def __add__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.add)

    def __radd__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.add)

    def __mul__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.mul)

    def __rmul__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.mul)

    def __mod__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.mod)

    def __getitem__(self, key: Any) -> Callable[[Any], Any]:
        return lambda value: value[key]
