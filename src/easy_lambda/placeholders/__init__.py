"""Type-flavoured placeholder singletons for building lambdas."""

from ._boolean import _Boolean
from ._containers import _Dict, _List, _Tuple
from ._number import _Number
from ._object import _Object
from ._string import _String

N = _Number()
S = _String()
B = _Boolean()
L = _List()
T = _Tuple()
D = _Dict()
O = _Object()  # noqa: E741

__all__ = ["B", "D", "L", "N", "O", "S", "T"]
