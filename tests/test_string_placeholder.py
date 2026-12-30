"""Tests for the S string placeholder."""

import pytest

from easy_lambda import S, X, combine


def test_upper_and_lower() -> None:
    """Test upper and lower method factories."""
    assert S.upper()("hello") == "HELLO"
    assert S.lower()("HELLO") == "hello"


def test_strip_variants() -> None:
    """Test strip method factories with and without arguments."""
    assert S.strip()("  hello  ") == "hello"
    assert S.strip("xy")("xyhelloyx") == "hello"
    assert S.lstrip(" ")("  hello  ") == "hello  "
    assert S.rstrip(" ")("  hello  ") == "  hello"


def test_replace_with_arguments() -> None:
    """Test replace method factory with positional arguments."""
    assert S.replace("world", "there")("hello world") == "hello there"
    assert S.replace("a", "b", 1)("banana") == "bbnana"


def test_split_with_args_and_kwargs() -> None:
    """Test split method factory with positional and keyword arguments."""
    assert S.split(",")("a,b,c") == ["a", "b", "c"]
    assert S.split(",", 1)("a,b,c") == ["a", "b,c"]
    assert S.split(sep=",", maxsplit=1)("a,b,c") == ["a", "b,c"]
    assert S.split()("a  b\tc") == ["a", "b", "c"]


def test_format_with_args_and_kwargs() -> None:
    """Test format method factory with positional and keyword arguments."""
    assert S.format("world")("hello {}") == "hello world"
    assert S.format(name="Ada")("Hello, {name}!") == "Hello, Ada!"


def test_startswith_and_endswith() -> None:
    """Test startswith and endswith method factories with argument forms."""
    assert S.startswith("he")("hello") is True
    assert S.startswith(("hi", "he"))("hello") is True
    assert S.startswith("ell", 1, 4)("hello") is True
    assert S.startswith("lo", 3)("hello") is True
    assert S.startswith("he", 1)("hello") is False
    assert S.endswith("lo")("hello") is True
    assert S.endswith(("la", "lo"))("hello") is True
    assert S.endswith("he")("hello") is False


def test_other_string_methods() -> None:
    """Test additional string method factories such as join and count."""
    assert S.join(("-", "_"))("x") == "-x_"
    assert S.count("a")("banana") == 3
    assert S.title()("hello world") == "Hello World"
    assert S.find("lo")("hello") == 3
    assert S.zfill(5)("42") == "00042"


def test_addition_and_reflected_addition() -> None:
    """Test string concatenation in both operand directions."""
    assert (S + "!")("hi") == "hi!"
    assert ("pre_" + S)("fix") == "pre_fix"


def test_multiplication_and_reflected_multiplication() -> None:
    """Test string repetition in both operand directions."""
    assert (S * 3)("ab") == "ababab"
    assert (3 * S)("ab") == "ababab"
    assert (S * 0)("ab") == ""
    assert (0 * S)("ab") == ""


def test_percent_formatting() -> None:
    """Test percent formatting with single, tuple, and mapping arguments."""
    assert (S % "world")("Hello %s") == "Hello world"
    assert (S % ("a", 2))("%s=%d") == "a=2"
    assert (S % {"name": "Ada"})("Hi %(name)s") == "Hi Ada"


def test_indexing() -> None:
    """Test single and negative indexing."""
    assert S[0]("hello") == "h"
    assert S[-1]("hello") == "o"
    assert S[4]("hello") == "o"


def test_slicing() -> None:
    """Test slicing with start, stop, negative, and step values."""
    assert S[1:4]("hello") == "ell"
    assert S[:2]("hello") == "he"
    assert S[2:]("hello") == "llo"
    assert S[-2:]("hello") == "lo"
    assert S[::-1]("hello") == "olleh"
    assert S[::2]("hello") == "hlo"


def test_contains() -> None:
    """Test contains helper for substrings."""
    assert S.contains("ell")("hello") is True
    assert S.contains("lo")("hello") is True
    assert S.contains("xyz")("hello") is False
    assert S.contains("")("hello") is True


def test_comparisons() -> None:
    """Test comparison lambdas inherited from the placeholder base."""
    assert (S == "hello")("hello") is True
    assert (S == "hello")("world") is False
    assert (S != "hello")("world") is True
    assert (S != "hello")("hello") is False
    assert (S < "m")("hello") is True
    assert (S <= "hello")("hello") is True
    assert (S > "a")("hello") is True
    assert (S >= "hello")("hello") is True
    assert (S < "a")("hello") is False
    assert (S > "z")("hello") is False
    assert (S <= "a")("hello") is False
    assert (S >= "z")("hello") is False


def test_operations_with_placeholder_itself() -> None:
    """Test string operations combining S with S."""
    assert (S + S)("ab") == "abab"
    assert (S == S)("anything") is True
    assert (S != S)("anything") is False
    assert (S <= S)("anything") is True
    assert (S >= S)("anything") is True
    assert (S < S)("anything") is False


def test_unknown_method_raises_attribute_error() -> None:
    """Test accessing an unknown or private string attribute raises AttributeError."""
    with pytest.raises(AttributeError, match="has no method"):
        _ = S.definitely_not_a_method
    with pytest.raises(AttributeError, match="_missing_attribute"):
        _ = S._missing_attribute


def test_pipeline_with_x() -> None:
    """Test pipeline integration with X combining strip, lower, and suffix append."""
    pipeline = X(S.strip(), S.lower(), S + "-suffix")
    assert pipeline("  Hello World  ") == "hello world-suffix"


def test_pipeline_with_combine() -> None:
    """Test pipeline integration with combine and multiple string operations."""
    pipeline = combine(S.strip(), S.replace("cat", "dog"), S + "!")
    assert pipeline("  cat  ") == "dog!"
