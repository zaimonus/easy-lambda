"""Tests for boolean, list, tuple, and dict placeholder expressions."""

import pytest

from easy_lambda import AND, NOT, B, D, F, L, M, N, T, X


def test_boolean_and_operator() -> None:
    """Test that B supports bitwise-and expressions."""
    assert (B & True)(True) is True
    assert (B & True)(False) is False
    assert (B & 0b1100)(0b1010) == 0b1000


def test_boolean_reflected_and_operator() -> None:
    """Test that B supports reflected bitwise-and expressions."""
    assert (True & B)(True) is True
    assert (True & B)(False) is False
    assert (0b1100 & B)(0b1010) == 0b1000


def test_boolean_or_operator() -> None:
    """Test that B supports bitwise-or expressions."""
    assert (B | False)(False) is False
    assert (B | False)(True) is True
    assert (B | 0b0101)(0b1010) == 0b1111


def test_boolean_reflected_or_operator() -> None:
    """Test that B supports reflected bitwise-or expressions."""
    assert (False | B)(False) is False
    assert (False | B)(True) is True
    assert (0b0101 | B)(0b1010) == 0b1111


def test_boolean_xor_operator() -> None:
    """Test that B supports bitwise-xor expressions."""
    assert (B ^ True)(True) is False
    assert (B ^ True)(False) is True
    assert (B ^ 0b1100)(0b1010) == 0b0110


def test_boolean_reflected_xor_operator() -> None:
    """Test that B supports reflected bitwise-xor expressions."""
    assert (True ^ B)(True) is False
    assert (True ^ B)(False) is True
    assert (0b1100 ^ B)(0b1010) == 0b0110


def test_boolean_invert_is_logical_not() -> None:
    """Test that ~B negates truthiness and returns a bool."""
    assert (~B)(True) is False
    assert (~B)(False) is True
    assert (~B)(0) is True
    assert (~B)(1) is False
    assert (~B)([]) is True
    assert (~B)([1]) is False


def test_boolean_comparisons() -> None:
    """Test that B supports equality and ordering comparisons."""
    assert (B == 1)(True) is True
    assert (B != 1)(False) is True
    assert (B < 1)(0) is True
    assert (B < 1)(1) is False
    assert (B <= 1)(1) is True
    assert (B > 0)(1) is True
    assert (B >= 0)(0) is True


def test_boolean_reflected_comparisons() -> None:
    """Test that reflected comparisons against B use the mirrored operator."""
    assert (1 > B)(0) is True  # noqa: SIM300
    assert (1 >= B)(1) is True  # noqa: SIM300
    assert (0 < B)(1) is True  # noqa: SIM300
    assert (0 <= B)(0) is True  # noqa: SIM300


def test_boolean_placeholder_operands() -> None:
    """Test that B operators with B on both sides reuse the value."""
    assert (B & B)(True) is True
    assert (B | B)(False) is False
    assert (B ^ B)(True) is False


def test_boolean_placeholder_rejects_truthiness() -> None:
    """Test that using B as a bool raises TypeError."""
    with pytest.raises(TypeError, match="cannot be used as a boolean"):
        bool(B)


def test_list_indexing_and_slicing() -> None:
    """Test that L supports integer indexing and slicing."""
    assert (L[0])([10, 20, 30]) == 10
    assert (L[-1])([10, 20, 30]) == 30
    assert (L[1:])([10, 20, 30]) == [20, 30]
    assert (L[::-1])([10, 20, 30]) == [30, 20, 10]


def test_tuple_indexing_and_slicing() -> None:
    """Test that T supports integer indexing and slicing."""
    assert (T[0])((10, 20, 30)) == 10
    assert (T[-1])((10, 20, 30)) == 30
    assert (T[1:])((10, 20, 30)) == (20, 30)
    assert (T[::-1])((10, 20, 30)) == (30, 20, 10)


def test_list_addition_and_reflected_addition() -> None:
    """Test that L supports + and reflected + concatenation."""
    assert (L + [3])([1, 2]) == [1, 2, 3]
    assert ([0] + L)([1, 2]) == [0, 1, 2]


def test_tuple_addition_and_reflected_addition() -> None:
    """Test that T supports + and reflected + concatenation."""
    assert (T + (3,))((1, 2)) == (1, 2, 3)
    assert ((0,) + T)((1, 2)) == (0, 1, 2)


def test_list_multiplication_and_reflected_multiplication() -> None:
    """Test that L supports * and reflected * repetition."""
    assert (L * 2)([1, 2]) == [1, 2, 1, 2]
    assert (2 * L)([1, 2]) == [1, 2, 1, 2]


def test_tuple_multiplication_and_reflected_multiplication() -> None:
    """Test that T supports * and reflected * repetition."""
    assert (T * 2)((1, 2)) == (1, 2, 1, 2)
    assert (2 * T)((1, 2)) == (1, 2, 1, 2)


def test_list_methods_and_mutations_via_proxy() -> None:
    """Test that L proxies list methods including safe mutations."""
    assert (L.count(1))([1, 2, 1]) == 2
    assert (L.index(2))([1, 2, 3]) == 1
    assert (L.index(1, 1))([1, 2, 1]) == 2

    data = [3, 1, 2]
    assert L.sort()(data) is None
    assert data == [1, 2, 3]
    assert L.append(4)(data) is None
    assert data == [1, 2, 3, 4]
    assert L.pop()(data) == 4
    assert data == [1, 2, 3]
    L.reverse()(data)
    assert data == [3, 2, 1]


def test_tuple_methods_via_proxy() -> None:
    """Test that T proxies tuple methods such as count and index."""
    assert (T.count(1))((1, 2, 1)) == 2
    assert (T.index(2))((1, 2, 3)) == 1
    assert (T.index(1, 1))((1, 2, 1)) == 2


def test_sequence_method_errors_propagate() -> None:
    """Test that missing values raise ValueError from sequence methods."""
    with pytest.raises(ValueError, match="not in list"):
        L.index(9)([1, 2])
    with pytest.raises(ValueError, match="not in tuple"):
        T.index(9)((1, 2))


def test_sequence_placeholder_operands() -> None:
    """Test that L and T operators with placeholders reuse the value."""
    assert (L + L)([1, 2]) == [1, 2, 1, 2]
    assert (T + T)((1, 2)) == (1, 2, 1, 2)
    assert (L == L)([1, 2]) is True


def test_containers_contains() -> None:
    """Test that L, T, and D support contains membership predicates."""
    assert L.contains(2)([1, 2, 3]) is True
    assert L.contains(9)([1, 2, 3]) is False
    assert T.contains("b")(("a", "b")) is True
    assert T.contains("z")(("a", "b")) is False
    assert D.contains("a")({"a": 1}) is True
    assert D.contains("z")({"a": 1}) is False


def test_dict_indexing_and_missing_key() -> None:
    """Test that D supports key indexing and propagates missing-key errors."""
    assert (D["a"])({"a": 1, "b": 2}) == 1
    with pytest.raises(KeyError, match="missing"):
        D["missing"]({"a": 1})


def test_dict_get_with_and_without_default() -> None:
    """Test that D.get supports calls with and without a default."""
    assert (D.get("a"))({"a": 1}) == 1
    assert (D.get("missing"))({"a": 1}) is None
    assert (D.get("missing", 0))({"a": 1}) == 0


def test_dict_keys_values_items_method_factories() -> None:
    """Test that D exposes keys, values, and items as method factories."""
    mapping = {"a": 1, "b": 2}
    assert list(D.keys()(mapping)) == ["a", "b"]
    assert list(D.values()(mapping)) == [1, 2]
    assert list(D.items()(mapping)) == [("a", 1), ("b", 2)]


def test_dict_merge_and_reflected_merge() -> None:
    """Test that D supports | and reflected | dictionary merging."""
    assert (D | {"b": 2})({"a": 1}) == {"a": 1, "b": 2}
    assert (D | {"a": 9})({"a": 1}) == {"a": 9}
    assert ({"a": 0} | D)({"a": 1, "b": 2}) == {"a": 1, "b": 2}
    assert ({"x": 9, "a": 0} | D)({"a": 1, "b": 2}) == {"x": 9, "a": 1, "b": 2}


def test_dict_placeholder_merge_operands() -> None:
    """Test that D | D applies the merge to the same dictionary."""
    assert (D | D)({"a": 1}) == {"a": 1}


def test_dict_update_via_proxy() -> None:
    """Test that D can update a dictionary through a proxied method."""
    mapping = {"a": 1}
    assert D.update({"b": 2})(mapping) is None
    assert mapping == {"a": 1, "b": 2}


def test_unknown_method_access_raises_attribute_error() -> None:
    """Test that unknown method access raises AttributeError for each placeholder."""
    for name, placeholder in (("B", B), ("L", L), ("T", T), ("D", D)):
        with pytest.raises(AttributeError, match=f"{name} has no method 'missing'"):
            _ = placeholder.missing


def test_type_specific_unavailable_methods_raise_attribute_error() -> None:
    """Test that methods from other container types raise AttributeError."""
    with pytest.raises(AttributeError, match="append"):
        _ = T.append
    with pytest.raises(AttributeError, match="keys"):
        _ = L.keys
    with pytest.raises(AttributeError, match="append"):
        _ = D.append


def test_private_attribute_access_raises_attribute_error() -> None:
    """Test that private attribute access raises AttributeError for each placeholder."""
    for placeholder in (B, L, T, D):
        with pytest.raises(AttributeError, match="_private"):
            _ = placeholder._private


def test_builtin_filter_map_sorted_with_placeholders() -> None:
    """Test that filter, map, and sorted accept placeholder lambdas."""
    assert list(filter(B > 1, [0, 1, 2, 3])) == [2, 3]
    assert list(map(L[0], [[1, 2], [3, 4]])) == [1, 3]
    assert list(map(T[-1], [(1, 2), (3, 4)])) == [2, 4]
    assert sorted([{"n": 2}, {"n": 1}], key=D["n"]) == [{"n": 1}, {"n": 2}]
    assert sorted([(2, "b"), (1, "a")], key=T[0]) == [(1, "a"), (2, "b")]
    assert sorted([[3], [1], [2]], key=L[0]) == [[1], [2], [3]]


def test_iterator_helpers_with_placeholders() -> None:
    """Test that F and M integrate placeholder expressions."""
    assert list(F(T.contains(1), [(1, 2), (2, 3), (1,)])) == [(1, 2), (1,)]
    assert list(M(D.get("a", 0), [{"a": 1}, {"b": 2}])) == [1, 0]
    assert list(M(L[1:], [[1, 2], [3, 4, 5]])) == [[2], [4, 5]]


def test_combined_expressions_and_predicates() -> None:
    """Test placeholder expressions combined through pipelines and predicates."""
    assert X(L.count(1), N > 0)([1, 2, 1]) is True
    assert X(D.get("a", 0), N * 2)({"a": 3}) == 6
    assert X(T[::-1], L[0])((1, 2, 3)) == 3
    predicate = AND(D.contains("a"), NOT(D.contains("z")))
    assert predicate({"a": 1}) is True
    assert predicate({"b": 2}) is False
