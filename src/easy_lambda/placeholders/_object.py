from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ._base import _Placeholder


class _Object(_Placeholder):
    """Object placeholder that turns attribute access into a lambda."""

    __slots__ = ()

    _name = "O"

    def __getattr__(self, name: str) -> Callable[[Any], Any]:
        if name.startswith("_"):
            raise AttributeError(name)
        return lambda value: getattr(value, name)
