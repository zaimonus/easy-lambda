from __future__ import annotations

import operator
from collections.abc import Callable
from typing import Any

from ._base import _Placeholder


class _Boolean(_Placeholder):
    """Boolean placeholder supporting logical bitwise operators."""

    __slots__ = ()

    _name = "B"
    _method_types = (bool, int)

    def __and__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.and_)

    def __rand__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.and_)

    def __or__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.or_)

    def __ror__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.or_)

    def __xor__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.xor)

    def __rxor__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.xor)

    def __invert__(self) -> Callable[[Any], Any]:
        return lambda value: not value
