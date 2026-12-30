"""Tests for the object placeholder and shared placeholder base behavior."""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any

import pytest

from easy_lambda import B, D, L, N, O, S, T, X, combine

ALL_PLACEHOLDERS = [N, S, B, L, T, D, O]


@dataclass
class _Address:
    """Postal address used by object placeholder tests."""

    city: str
    postal_code: str


@dataclass
class _Person:
    """Person with nested attributes and methods for object placeholder tests."""

    name: str
    address: _Address

    def greet(self, greeting: str) -> str:
        """Return a greeting addressed to this person."""
        return f"{greeting}, {self.name}!"

    def display_name(self) -> str:
        """Return the person's name in uppercase."""
        return self.name.upper()


@dataclass
class _Organization:
    """Organization embedding a person and address for nested pipeline tests."""

    lead: _Person
    office: _Address


class _Config:
    """Plain class with attributes used to test O on class objects."""

    label = "default"
    version = 3

    @staticmethod
    def format_label(prefix: str) -> str:
        """Return the label prefixed with the given string."""
        return f"{prefix}:{_Config.label}"


def test_object_placeholder_reads_simple_object_attributes() -> None:
    """O.attr reads attributes from simple namespace objects."""
    obj = SimpleNamespace(alpha=1, beta="two")
    alpha_accessor = O.alpha
    assert callable(alpha_accessor)
    assert alpha_accessor(obj) == 1
    assert O.beta(obj) == "two"


def test_object_placeholder_reads_dataclass_attributes() -> None:
    """O.attr reads fields from dataclass instances."""
    address = _Address(city="Berlin", postal_code="10115")
    person = _Person(name="Ada", address=address)
    assert O.name(person) == "Ada"
    assert O.address(person) == address
    assert O.city(address) == "Berlin"


def test_object_placeholder_reads_class_attributes() -> None:
    """O.attr reads class attributes and static methods from class objects."""
    assert O.label(_Config) == "default"
    assert O.version(_Config) == 3
    assert O.format_label(_Config)("cfg") == "cfg:default"


def test_object_placeholder_combines_nested_attribute_access() -> None:
    """X and combine compose O accessors for nested and chained attributes."""
    person = _Person("Ada", _Address("Berlin", "10115"))
    organization = _Organization(person, _Address("Munich", "80331"))
    assert X(O.address, O.city)(person) == "Berlin"
    assert combine(O.lead, O.address, O.city)(organization) == "Berlin"
    assert combine(O.office, O.postal_code)(organization) == "80331"


def test_object_placeholder_combines_method_and_attribute_pipelines() -> None:
    """O composes with method accessors and functions in X/combine pipelines."""
    person = _Person("Ada", _Address("Berlin", "10115"))
    assert O.display_name(person)() == "ADA"
    assert combine(O.greet)(person)("Hello") == "Hello, Ada!"
    assert X(O.name, str.upper, len)(person) == 3
    assert combine(O.address, O.city, str.lower)(person) == "berlin"


def test_object_placeholder_missing_attribute_raises_when_called() -> None:
    """O accepts a missing attribute at access time but fails when the lambda runs."""
    accessor = O.missing
    assert callable(accessor)
    obj = SimpleNamespace(present=1)
    with pytest.raises(AttributeError, match="missing"):
        accessor(obj)


@pytest.mark.parametrize("attribute_name", ["_private", "__made_up__"])
def test_object_placeholder_rejects_underscore_attribute_access(attribute_name: str) -> None:
    """O rejects underscored and dunder attributes at placeholder access time."""
    with pytest.raises(AttributeError, match=attribute_name):
        getattr(O, attribute_name)


def test_object_placeholder_returns_callable_attribute_without_calling() -> None:
    """O returns a callable attribute as-is rather than invoking it."""
    person = _Person("Ada", _Address("Berlin", "10115"))
    bound_method = O.greet(person)
    assert callable(bound_method)
    assert bound_method == person.greet
    assert bound_method("Hello") == "Hello, Ada!"
    namespace = SimpleNamespace(callback=lambda value: value * 2)
    callback = O.callback(namespace)
    assert callback is namespace.callback
    assert callback(3) == 6


@pytest.mark.parametrize(
    ("placeholder", "expected_repr"),
    [
        (N, "N"),
        (S, "S"),
        (B, "B"),
        (L, "L"),
        (T, "T"),
        (D, "D"),
        (O, "O"),
    ],
)
def test_placeholder_repr_matches_name(placeholder: Any, expected_repr: str) -> None:
    """repr() of each placeholder returns its single-letter name."""
    assert repr(placeholder) == expected_repr


@pytest.mark.parametrize("placeholder", ALL_PLACEHOLDERS)
def test_placeholder_bool_raises_type_error(placeholder: Any) -> None:
    """Bool conversion of any placeholder raises TypeError."""
    with pytest.raises(TypeError, match="cannot be used as a boolean"):
        bool(placeholder)


@pytest.mark.parametrize("placeholder", ALL_PLACEHOLDERS)
def test_placeholder_iter_raises_type_error(placeholder: Any) -> None:
    """Direct iteration of any placeholder raises TypeError."""
    with pytest.raises(TypeError, match="cannot be iterated directly"):
        iter(placeholder)


@pytest.mark.parametrize("placeholder", [L, S, T, D])
def test_container_placeholders_prevent_fallback_iteration(placeholder: Any) -> None:
    """Container placeholders reject list() instead of falling back to __getitem__."""
    with pytest.raises(TypeError, match="cannot be iterated directly"):
        list(placeholder)


@pytest.mark.parametrize(
    ("placeholder", "method_name"),
    [
        (N, "no_such_method"),
        (N, "append"),
        (S, "no_such_method"),
        (S, "append"),
        (B, "append"),
        (L, "no_such_method"),
        (L, "get"),
        (T, "no_such_method"),
        (T, "append"),
        (D, "no_such_method"),
        (D, "append"),
    ],
)
def test_unknown_placeholder_method_raises_attribute_error(
    placeholder: Any, method_name: str
) -> None:
    """Accessing an unsupported method on a placeholder raises AttributeError."""
    with pytest.raises(AttributeError, match="has no method"):
        getattr(placeholder, method_name)


def test_placeholder_self_comparisons_compare_value_to_itself() -> None:
    """Comparing a placeholder with a placeholder compares the value to itself."""
    assert (N == N)(5) is True
    assert (N != N)(5) is False
    assert (N < N)(5) is False
    assert (N <= N)(5) is True
    assert (N > N)(5) is False
    assert (N >= N)(5) is True
    assert (N == S)(5) is True


def test_placeholder_comparisons_with_values_apply_operators() -> None:
    """Placeholder comparisons with concrete values build comparison lambdas."""
    assert (N == 5)(5) is True
    assert (N == 5)(4) is False
    assert (5 == N)(5) is True  # noqa: SIM300  # ty: ignore[not-callable]
    assert (N < 10)(9) is True
    assert (10 > N)(9) is True  # noqa: SIM300


def test_placeholder_self_operations_reuse_the_input_value() -> None:
    """Binary operations combining a placeholder with itself reuse the input value."""
    assert (N + N)(4) == 8
    assert (N - N)(4) == 0
    assert (S + S)("ab") == "abab"
