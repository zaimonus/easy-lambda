"""Lazy iterator helpers wrapping common iterator utilities."""

from __future__ import annotations

import itertools
from collections.abc import Callable, Iterable, Iterator
from typing import Any


def F(predicate: Callable[[Any], Any], iterable: Iterable[Any]) -> Iterator[Any]:
    """Lazy wrapper around the built-in ``filter``."""
    return filter(predicate, iterable)


def M(
    function: Callable[..., Any], *iterables: Iterable[Any], strict: bool = False
) -> Iterator[Any]:
    """Lazy wrapper around the built-in ``map``."""
    return map(function, *iterables, strict=strict)


R = range


def G(start: int | float = 0, step: int | float = 1) -> Iterator[int | float]:
    """Return an infinite iterator starting at ``start``, advancing by ``step``."""
    return itertools.count(start, step)


__all__ = ["F", "G", "M", "R"]
