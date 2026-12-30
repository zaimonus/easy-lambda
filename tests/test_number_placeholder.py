"""Tests for the numeric placeholder ``N``."""

import pytest

from easy_lambda import N


def test_arithmetic_operators() -> None:
    """Test arithmetic operators with N on the left."""
    assert (N + 7)(3) == 10
    assert (N - 7)(3) == -4
    assert (N * 7)(3) == 21
    assert (N / 2)(3) == 1.5
    assert (N // 2)(7) == 3
    assert (N % 4)(11) == 3
    assert (N**2)(3) == 9


def test_reflected_arithmetic_operators() -> None:
    """Test reflected arithmetic operators with N on the right."""
    assert (7 + N)(3) == 10
    assert (7 - N)(3) == 4
    assert (7 * N)(3) == 21
    assert (7 / N)(2) == 3.5
    assert (7 // N)(2) == 3
    assert (7 % N)(4) == 3
    assert (2**N)(3) == 8


def test_pow_with_modulo() -> None:
    """Test pow with and without modulo and N as base or exponent."""
    assert pow(N, 3)(2) == 8
    assert pow(2, N)(3) == 8
    assert pow(N, 2, 5)(3) == 4
    assert pow(2, N, 5)(3) == 3  # ty: ignore[no-matching-overload]


def test_bitwise_and_shift_operators() -> None:
    """Test bitwise and shift operators with N on the left."""
    assert (N & 0b1100)(0b1010) == 0b1000
    assert (N | 0b0011)(0b0100) == 0b0111
    assert (N ^ 0b1111)(0b1010) == 0b0101
    assert (N << 2)(3) == 12
    assert (N >> 1)(8) == 4


def test_reflected_bitwise_and_shift_operators() -> None:
    """Test reflected bitwise and shift operators with N on the right."""
    assert (0b1100 & N)(0b1010) == 0b1000
    assert (0b0011 | N)(0b0100) == 0b0111
    assert (0b1111 ^ N)(0b1010) == 0b0101
    assert (3 << N)(2) == 12
    assert (16 >> N)(2) == 4


def test_divmod() -> None:
    """Test divmod with N as dividend and divisor."""
    assert divmod(N, 4)(11) == (2, 3)
    assert divmod(11, N)(4) == (2, 3)


def test_unary_operators() -> None:
    """Test unary negation, positive, invert, and abs."""
    assert (-N)(3) == -3
    assert (+N)(-3) == -3
    assert (~N)(5) == -6
    assert abs(N)(-5) == 5


def test_round() -> None:
    """Test round with and without ndigits."""
    assert round(N)(2.6) == 3
    assert round(N, 2)(3.14159) == 3.14
    assert round(N, -1)(1234) == 1230


def test_rich_comparisons() -> None:
    """Test rich comparisons with N on the left."""
    assert (N == 3)(3) is True
    assert (N == 3)(4) is False
    assert (N != 3)(4) is True
    assert (N != 3)(3) is False
    assert (N < 3)(2) is True
    assert (N < 3)(3) is False
    assert (N <= 3)(3) is True
    assert (N <= 3)(4) is False
    assert (N > 3)(4) is True
    assert (N > 3)(3) is False
    assert (N >= 3)(3) is True
    assert (N >= 3)(2) is False


def test_reflected_comparisons() -> None:
    """Test reflected rich comparisons with N on the right."""
    assert (3 == N)(3) is True  # noqa: SIM300  # ty: ignore[not-callable]
    assert (3 == N)(4) is False  # noqa: SIM300  # ty: ignore[not-callable]
    assert (3 != N)(4) is True  # noqa: SIM300  # ty: ignore[not-callable]
    assert (3 != N)(3) is False  # noqa: SIM300  # ty: ignore[not-callable]
    assert (3 < N)(4) is True  # noqa: SIM300
    assert (3 < N)(2) is False  # noqa: SIM300
    assert (3 <= N)(3) is True  # noqa: SIM300
    assert (3 <= N)(2) is False  # noqa: SIM300
    assert (3 > N)(2) is True  # noqa: SIM300
    assert (3 > N)(3) is False  # noqa: SIM300
    assert (3 >= N)(3) is True  # noqa: SIM300
    assert (3 >= N)(4) is False  # noqa: SIM300


def test_placeholder_with_itself() -> None:
    """Test operations with N on both sides."""
    assert (N + N)(3) == 6
    assert (N - N)(3) == 0
    assert (N * N)(3) == 9
    assert (N / N)(2) == 1.0
    assert (N // N)(7) == 1
    assert (N % N)(7) == 0
    assert (N**N)(3) == 27
    assert divmod(N, N)(7) == (1, 0)
    assert (N == N)(5) is True
    assert (N != N)(5) is False
    assert (N < N)(5) is False
    assert (N <= N)(5) is True
    assert (N > N)(5) is False
    assert (N >= N)(5) is True


def test_numeric_method_proxying() -> None:
    """Test calling numeric methods through N."""
    assert N.is_integer()(3.0) is True
    assert N.is_integer()(3.5) is False
    assert N.bit_length()(8) == 4
    assert N.conjugate()(2 + 3j) == 2 - 3j
    assert N.as_integer_ratio()(0.75) == (3, 4)
    assert N.to_bytes(2, "big")(258) == b"\x01\x02"


def test_unknown_method_raises_attribute_error() -> None:
    """Test that unknown and non-numeric method access raises AttributeError."""
    with pytest.raises(AttributeError, match="upper"):
        _ = N.upper
    with pytest.raises(AttributeError, match="does_not_exist"):
        _ = N.does_not_exist
    with pytest.raises(AttributeError, match="_private"):
        _ = N._private


def test_map_integration() -> None:
    """Test using an N expression as a map function."""
    assert list(map(N * 2, [1, 2, 3])) == [2, 4, 6]


def test_filter_integration() -> None:
    """Test using N expressions as filter predicates."""
    assert list(filter(N > 0, [-2, -1, 0, 1, 2])) == [1, 2]
    assert list(filter(N.is_integer(), [1, 2.5, 3.0])) == [1, 3.0]


def test_sorted_integration() -> None:
    """Test using N expressions as sorted key functions."""
    assert sorted([3, 1, 2], key=N * -1) == [3, 2, 1]
    assert sorted([-3, 1, -2], key=abs(N)) == [1, -2, -3]
