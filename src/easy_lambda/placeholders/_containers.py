from __future__ import annotations

import operator
from collections.abc import Callable
from typing import Any

from ._base import _Placeholder


class _SequencePlaceholder(_Placeholder):
    """Shared behavior for list- and tuple-like placeholders."""

    __slots__ = ()

    def __add__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.add)

    def __radd__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.add)

    def __mul__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.mul)

    def __rmul__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.mul)

    def __getitem__(self, key: Any) -> Callable[[Any], Any]:
        return lambda value: value[key]


class _List(_SequencePlaceholder):
    __slots__ = ()

    _name = "L"
    _method_types = (list,)


class _Tuple(_SequencePlaceholder):
    __slots__ = ()

    _name = "T"
    _method_types = (tuple,)


class _Dict(_Placeholder):
    __slots__ = ()

    _name = "D"
    _method_types = (dict,)

    def __or__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.or_)

    def __ror__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.or_)

    def __getitem__(self, key: Any) -> Callable[[Any], Any]:
        return lambda value: value[key]
