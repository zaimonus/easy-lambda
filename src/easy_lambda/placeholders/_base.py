from __future__ import annotations

import operator
from collections.abc import Callable, Iterator
from typing import Any, ClassVar


class _PlaceholderBooleanError(TypeError):
    """Raised when a placeholder is used in a boolean context."""

    def __init__(self, name: str) -> None:
        super().__init__(
            f"{name} is a placeholder and cannot be used as a boolean; "
            "use AND(), OR(), or NOT() with predicates instead"
        )


class _PlaceholderIterationError(TypeError):
    """Raised when a placeholder is iterated directly."""

    def __init__(self, name: str) -> None:
        super().__init__(
            f"{name} is a placeholder and cannot be iterated directly; "
            "call the generated lambda with a real iterable first"
        )


class _PlaceholderAttributeError(AttributeError):
    """Raised when accessing an unsupported method on a placeholder."""

    def __init__(self, name: str, method: str) -> None:
        super().__init__(f"{name} has no method {method!r} on its placeholder type")


class _Placeholder:
    """Base class for placeholder values that build unary lambdas."""

    __slots__ = ()

    _name: ClassVar[str]
    _method_types: ClassVar[tuple[type, ...]] = ()

    def __repr__(self) -> str:
        return self._name

    def __bool__(self) -> bool:
        raise _PlaceholderBooleanError(self._name)

    def __iter__(self) -> Iterator[Any]:
        raise _PlaceholderIterationError(self._name)

    def _binary(self, other: Any, op: Callable[[Any, Any], Any]) -> Callable[[Any], Any]:
        if isinstance(other, _Placeholder):
            return lambda value: op(value, value)
        return lambda value: op(value, other)

    def _rbinary(self, other: Any, op: Callable[[Any, Any], Any]) -> Callable[[Any], Any]:
        if isinstance(other, _Placeholder):
            return lambda value: op(value, value)
        return lambda value: op(other, value)

    def _unary(self, op: Callable[[Any], Any]) -> Callable[[Any], Any]:
        return lambda value: op(value)

    def contains(self, item: Any) -> Callable[[Any], bool]:
        """Return a lambda that checks whether ``item`` is in the value."""
        return lambda value: item in value

    def __getattr__(self, name: str) -> Callable[..., Callable[[Any], Any]]:
        if name.startswith("_"):
            raise AttributeError(name)

        if not any(
            callable(getattr(method_type, name, None)) for method_type in self._method_types
        ):
            raise _PlaceholderAttributeError(self._name, name)

        def method(*args: Any, **kwargs: Any) -> Callable[[Any], Any]:
            return lambda value: getattr(value, name)(*args, **kwargs)

        return method

    def __eq__(self, other: Any) -> Any:  # noqa: ANN401
        return self._binary(other, operator.eq)

    def __ne__(self, other: Any) -> Any:  # noqa: ANN401
        return self._binary(other, operator.ne)

    def __lt__(self, other: Any) -> Callable[[Any], bool]:
        return self._binary(other, operator.lt)

    def __le__(self, other: Any) -> Callable[[Any], bool]:
        return self._binary(other, operator.le)

    def __gt__(self, other: Any) -> Callable[[Any], bool]:
        return self._binary(other, operator.gt)

    def __ge__(self, other: Any) -> Callable[[Any], bool]:
        return self._binary(other, operator.ge)
