"""Tests for function composition and predicate combinators."""

import pytest

from easy_lambda import (
    AND,
    NOT,
    OR,
    N,
    S,
    X,
    both,
    combine,
    either,
    negate,
)


def _recording_predicate(calls: list[str], name: str, result: bool):
    """Build a predicate that records each call and returns ``result``."""

    def predicate(value: object) -> bool:
        """Record the call and return the configured result."""
        calls.append(name)
        return result

    return predicate


def _boom(value: object) -> bool:
    """Raise an error when the predicate is evaluated."""
    raise RuntimeError("boom")


def test_x_is_combine_alias() -> None:
    """``X`` is the same object as ``combine``."""
    assert X is combine


def test_predicate_aliases_are_identical() -> None:
    """``AND``, ``OR``, and ``NOT`` are aliases for the predicate functions."""
    assert AND is both
    assert OR is either
    assert NOT is negate


def test_combine_with_zero_functions_returns_identity() -> None:
    """An empty ``combine`` pipeline returns its input unchanged."""
    identity = combine()
    sentinel = object()
    assert identity(sentinel) is sentinel
    assert identity(0) == 0
    assert identity("value") == "value"


def test_x_with_zero_functions_returns_identity() -> None:
    """An empty ``X`` pipeline returns its input unchanged."""
    identity = X()
    sentinel = object()
    assert identity(sentinel) is sentinel
    assert identity([1, 2, 3]) == [1, 2, 3]


def test_combine_with_one_function_returns_same_callable() -> None:
    """A single-function ``combine`` returns the given callable unchanged."""
    assert combine(len) is len
    assert combine(str.upper) is str.upper
    assert X(str.strip) is str.strip
    add_one = N + 1
    assert combine(add_one) is add_one
    assert X(add_one) is add_one


def test_combine_two_functions_apply_left_to_right() -> None:
    """Two functions are applied from left to right."""
    pipeline = combine(lambda value: value + 1, lambda value: value * 2)
    assert pipeline(3) == 8


def test_combine_many_functions_apply_left_to_right() -> None:
    """Three or more functions are applied from left to right."""
    pipeline = combine(
        lambda value: value + 1,
        lambda value: value * 2,
        lambda value: value - 3,
        lambda value: value**2,
    )
    assert pipeline(2) == 9


def test_combine_calls_functions_in_order() -> None:
    """Functions in a pipeline are called in the order they were passed."""
    calls: list[str] = []
    pipeline = combine(
        lambda value: (calls.append("first"), value + 1)[1],
        lambda value: (calls.append("second"), value * 3)[1],
        lambda value: (calls.append("third"), value - 2)[1],
    )
    assert pipeline(2) == 7
    assert calls == ["first", "second", "third"]


def test_combine_with_builtin_and_method_functions() -> None:
    """Built-in and unbound method functions compose with placeholders and each other."""
    assert combine(str.strip, str.upper, len)("  easy lambda  ") == 11
    assert combine(len, str)([1, 2, 3]) == "3"
    assert combine(abs, str)(-3) == "3"
    assert combine(str.split, len)("one two three") == 3


def test_combine_propagates_exceptions() -> None:
    """Exceptions raised by a pipeline stage propagate to the caller."""
    pipeline = combine(str.strip, int)
    with pytest.raises(ValueError, match="invalid literal"):
        pipeline("not a number")


def test_combine_integrates_with_number_placeholders() -> None:
    """Number placeholder expressions compose into numeric pipelines."""
    pipeline = combine(N + 1, N * 2, N - 3)
    assert pipeline(4) == 7
    assert X(N + 1, N * 2)(4) == 10
    assert combine(N**2, N + 1)(3) == 10


def test_combine_integrates_with_string_placeholders() -> None:
    """String placeholder expressions compose into string and mixed pipelines."""
    pipeline = combine(S.strip(), S.upper(), len)
    assert pipeline("  easy lambda  ") == 11
    assert X(S.strip(), S.upper(), S + "!")("  hi  ") == "HI!"
    assert combine(S.lower(), len)("ABCD") == 4


def test_both_requires_all_predicates() -> None:
    """``both`` is true only when every predicate is true."""
    in_range = both(N > 0, N < 10)
    assert in_range(5) is True
    assert in_range(0) is False
    assert in_range(10) is False


def test_either_requires_any_predicate() -> None:
    """``either`` is true when at least one predicate is true."""
    outside_range = either(N < 0, N > 10)
    assert outside_range(-1) is True
    assert outside_range(11) is True
    assert outside_range(5) is False


def test_both_short_circuits_left_to_right() -> None:
    """``both`` evaluates predicates left to right and stops at the first false."""
    calls: list[str] = []
    all_true = both(
        _recording_predicate(calls, "first", True),
        _recording_predicate(calls, "second", True),
        _recording_predicate(calls, "third", True),
    )
    assert all_true(object()) is True
    assert calls == ["first", "second", "third"]

    calls.clear()
    stops_early = both(
        _recording_predicate(calls, "first", True),
        _recording_predicate(calls, "second", False),
        _recording_predicate(calls, "third", True),
    )
    assert stops_early(object()) is False
    assert calls == ["first", "second"]

    assert both(lambda value: False, _boom)(object()) is False
    with pytest.raises(RuntimeError, match="boom"):
        both(lambda value: True, _boom)(object())


def test_either_short_circuits_left_to_right() -> None:
    """``either`` evaluates predicates left to right and stops at the first true."""
    calls: list[str] = []
    all_false = either(
        _recording_predicate(calls, "first", False),
        _recording_predicate(calls, "second", False),
        _recording_predicate(calls, "third", False),
    )
    assert all_false(object()) is False
    assert calls == ["first", "second", "third"]

    calls.clear()
    stops_early = either(
        _recording_predicate(calls, "first", False),
        _recording_predicate(calls, "second", True),
        _recording_predicate(calls, "third", False),
    )
    assert stops_early(object()) is True
    assert calls == ["first", "second"]

    assert either(lambda value: True, _boom)(object()) is True
    with pytest.raises(RuntimeError, match="boom"):
        either(lambda value: False, _boom)(object())


def test_empty_both_is_always_true() -> None:
    """``both`` with no predicates returns a predicate that is always true."""
    predicate = both()
    for value in (0, 1, "", "text", None, [], [1]):
        assert predicate(value) is True


def test_empty_either_is_always_false() -> None:
    """``either`` with no predicates returns a predicate that is always false."""
    predicate = either()
    for value in (0, 1, "", "text", None, [], [1]):
        assert predicate(value) is False


def test_negate_inverts_predicate() -> None:
    """``negate`` returns a predicate with the opposite boolean result."""
    is_positive = N > 0
    not_positive = negate(is_positive)
    assert not_positive(1) is False
    assert not_positive(0) is True
    assert not_positive(-5) is True
    assert NOT(N == 1)(1) is False
    assert NOT(N == 1)(2) is True


def test_negate_combined_predicates() -> None:
    """``negate`` works on predicates built with ``both`` and ``either``."""
    in_range = both(N > 0, N < 10)
    out_of_range = negate(in_range)
    assert out_of_range(-1) is True
    assert out_of_range(5) is False
    assert out_of_range(10) is True

    not_either = negate(either(N < 0, N > 10))
    assert not_either(5) is True
    assert not_either(-1) is False
    assert not_either(11) is False


def test_negate_propagates_exceptions() -> None:
    """Exceptions raised by a negated predicate propagate to the caller."""
    with pytest.raises(RuntimeError, match="boom"):
        negate(_boom)(object())


def test_predicates_return_actual_booleans() -> None:
    """Combined predicates always return ``bool`` values, not truthy objects."""
    assert both(lambda value: 1, lambda value: "yes")(object()) is True
    assert both(lambda value: 1, lambda value: "")(object()) is False
    assert either(lambda value: 0, lambda value: "yes")(object()) is True
    assert either(lambda value: 0, lambda value: "")(object()) is False
    assert negate(lambda value: 1)(object()) is False
    assert negate(lambda value: 0)(object()) is True
    assert both()(object()) is True
    assert either()(object()) is False
