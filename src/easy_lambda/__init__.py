"""Small, readable lambdas built from placeholder expressions."""

from .composition import X, combine
from .iterators import F, G, M, R
from .placeholders import B, D, L, N, O, S, T
from .predicates import AND, NOT, OR, both, either, negate

__all__ = [
    "AND",
    "B",
    "D",
    "F",
    "G",
    "L",
    "M",
    "N",
    "NOT",
    "O",
    "OR",
    "R",
    "S",
    "T",
    "X",
    "both",
    "combine",
    "either",
    "negate",
]
