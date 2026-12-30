from __future__ import annotations

import operator
from collections.abc import Callable
from typing import Any

from ._base import _Placeholder


class _Number(_Placeholder):
    """Numeric placeholder supporting operators and numeric methods."""

    __slots__ = ()

    _name = "N"
    _method_types = (int, float, complex)

    def __add__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.add)

    def __radd__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.add)

    def __sub__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.sub)

    def __rsub__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.sub)

    def __mul__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.mul)

    def __rmul__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.mul)

    def __truediv__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.truediv)

    def __rtruediv__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.truediv)

    def __floordiv__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.floordiv)

    def __rfloordiv__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.floordiv)

    def __mod__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.mod)

    def __rmod__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.mod)

    def __pow__(self, other: Any, modulo: Any = None) -> Callable[[Any], Any]:
        if modulo is None:
            return self._binary(other, operator.pow)
        return lambda value: pow(value, other, modulo)

    def __rpow__(self, other: Any, modulo: Any = None) -> Callable[[Any], Any]:
        if modulo is None:
            return self._rbinary(other, operator.pow)
        return lambda value: pow(other, value, modulo)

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

    def __lshift__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.lshift)

    def __rlshift__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.lshift)

    def __rshift__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, operator.rshift)

    def __rrshift__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, operator.rshift)

    def __divmod__(self, other: Any) -> Callable[[Any], Any]:
        return self._binary(other, divmod)

    def __rdivmod__(self, other: Any) -> Callable[[Any], Any]:
        return self._rbinary(other, divmod)

    def __neg__(self) -> Callable[[Any], Any]:
        return self._unary(operator.neg)

    def __pos__(self) -> Callable[[Any], Any]:
        return self._unary(operator.pos)

    def __invert__(self) -> Callable[[Any], Any]:
        return self._unary(operator.invert)

    def __abs__(self) -> Callable[[Any], Any]:
        return self._unary(abs)

    def __round__(self, ndigits: Any = None) -> Callable[[Any], Any]:
        if ndigits is None:
            return lambda value: round(value)
        return lambda value: round(value, ndigits)
