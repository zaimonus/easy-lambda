"""Composition helpers for building unary function pipelines."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any


def combine(*functions: Callable[[Any], Any]) -> Callable[[Any], Any]:
    """Combine unary functions into a left-to-right pipeline.

    The functions are applied in the order they are passed:
    ``combine(f, g)(value)`` is ``g(f(value))``.
    """
    if not functions:
        return lambda value: value

    if len(functions) == 1:
        return functions[0]

    def combined(value: Any) -> Any:
        for function in functions:
            value = function(value)
        return value

    return combined


X = combine

__all__ = ["X", "combine"]
