"""Small, readable lambdas built from placeholder expressions."""

from .composition import X, combine
from .iterators import F, G, M, R
from .placeholders import B, D, L, N, S, T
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


def main() -> None:
    print("Hello from easy-lambda!")
