"""Predicate combinators for combining unary boolean functions."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any


def both(*predicates: Callable[[Any], Any]) -> Callable[[Any], bool]:
    """Return a predicate that is true when all predicates are true."""

    def combined(value: Any) -> bool:
        return all(predicate(value) for predicate in predicates)

    return combined


def either(*predicates: Callable[[Any], Any]) -> Callable[[Any], bool]:
    """Return a predicate that is true when any predicate is true."""

    def combined(value: Any) -> bool:
        return any(predicate(value) for predicate in predicates)

    return combined


def negate(predicate: Callable[[Any], Any]) -> Callable[[Any], bool]:
    """Return a predicate that negates ``predicate``."""

    def negated(value: Any) -> bool:
        return not predicate(value)

    return negated


AND = both
OR = either
NOT = negate

__all__ = ["AND", "NOT", "OR", "both", "either", "negate"]
