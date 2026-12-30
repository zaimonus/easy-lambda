"""Tests for the lazy iterator helpers in easy_lambda.iterators."""

import itertools

import pytest

from easy_lambda import F, G, M, N, R, X


class TestF:
    """Tests for the lazy filter wrapper F."""

    def test_filters_values(self) -> None:
        """Return only values that satisfy the predicate."""
        assert list(F(lambda value: value % 2 == 0, range(10))) == [0, 2, 4, 6, 8]

    def test_is_lazy(self) -> None:
        """Defer predicate calls until iteration begins."""
        calls: list[int] = []

        def predicate(value: int) -> bool:
            calls.append(value)
            return value > 0

        result = F(predicate, [-1, 0, 1, 2])
        assert calls == []
        assert next(result) == 1
        assert calls == [-1, 0, 1]

    def test_predicate_receives_values(self) -> None:
        """Pass each iterated value to the predicate."""
        seen: list[str] = []
        values = ["a", "bb", "ccc"]

        def predicate(value: str) -> bool:
            seen.append(value)
            return len(value) > 1

        assert list(F(predicate, values)) == ["bb", "ccc"]
        assert seen == values

    def test_placeholder_predicates(self) -> None:
        """Accept predicate expressions built from placeholders."""
        assert list(F(N > 2, [1, 2, 3, 4])) == [3, 4]
        assert list(F(N == 0, [-1, 0, 1, 0])) == [0, 0]


class TestM:
    """Tests for the lazy map wrapper M."""

    def test_maps_single_iterable(self) -> None:
        """Map a function over one iterable."""
        assert list(M(lambda value: value * 2, [1, 2, 3])) == [2, 4, 6]

    def test_maps_multiple_iterables(self) -> None:
        """Map a function over multiple iterables in parallel."""
        assert list(M(lambda a, b: a + b, [1, 2, 3], [10, 20, 30])) == [11, 22, 33]
        assert list(M(lambda a, b, c: a + b + c, [1], [2], [3])) == [6]

    def test_is_lazy(self) -> None:
        """Defer mapper calls until iteration begins."""
        calls: list[int] = []

        def mapper(value: int) -> int:
            calls.append(value)
            return value * 10

        result = M(mapper, [1, 2, 3])
        assert calls == []
        assert next(result) == 10
        assert calls == [1]

    def test_default_truncates_unequal_iterables(self) -> None:
        """Truncate to the shortest iterable by default."""
        assert list(M(lambda a, b: (a, b), [1, 2, 3], [10, 20])) == [(1, 10), (2, 20)]
        assert list(M(lambda a, b: (a, b), [1, 2], [10, 20, 30], strict=False)) == [
            (1, 10),
            (2, 20),
        ]

    def test_strict_true_raises_on_unequal_lengths(self) -> None:
        """Raise ValueError when strict mapping receives unequal lengths."""
        with pytest.raises(ValueError, match="argument 2 is longer than argument 1"):
            list(M(lambda a, b: a + b, [1, 2], [10, 20, 30], strict=True))

        with pytest.raises(ValueError, match="argument 2 is shorter than argument 1"):
            list(M(lambda a, b: a + b, [1, 2, 3], [10, 20], strict=True))

    def test_strict_true_accepts_equal_lengths(self) -> None:
        """Map values when strict mapping receives equal-length iterables."""
        assert list(M(lambda a, b: a + b, [1, 2], [10, 20], strict=True)) == [11, 22]

    def test_placeholder_expressions(self) -> None:
        """Accept expressions built from placeholders as mappers."""
        assert list(M(N * 2, [1, 2, 3])) == [2, 4, 6]
        assert list(M(N + 1, R(4))) == [1, 2, 3, 4]


class TestR:
    """Tests for the range alias R."""

    def test_is_range_alias(self) -> None:
        """Expose the built-in range type under the name R."""
        assert R is range

    def test_single_argument(self) -> None:
        """Match range behavior with a stop argument."""
        assert list(R(4)) == [0, 1, 2, 3]
        assert len(R(4)) == 4
        assert R(4)[2] == 2

    def test_two_arguments(self) -> None:
        """Match range behavior with start and stop arguments."""
        assert list(R(2, 6)) == [2, 3, 4, 5]

    def test_three_arguments(self) -> None:
        """Match range behavior with start, stop, and step arguments."""
        assert list(R(1, 10, 3)) == [1, 4, 7]
        assert list(R(5, 0, -2)) == [5, 3, 1]


class TestG:
    """Tests for the infinite generator G."""

    def test_default_start_and_step(self) -> None:
        """Start at zero and advance by one by default."""
        assert list(itertools.islice(G(), 5)) == [0, 1, 2, 3, 4]

    def test_custom_start_and_step(self) -> None:
        """Use the provided start and step values."""
        assert list(itertools.islice(G(10, 5), 4)) == [10, 15, 20, 25]
        assert list(itertools.islice(G(5, -1), 3)) == [5, 4, 3]

    def test_is_infinite(self) -> None:
        """Continue yielding values without terminating."""
        values = G()
        assert list(itertools.islice(values, 3)) == [0, 1, 2]
        assert list(itertools.islice(values, 3)) == [3, 4, 5]

    def test_float_start_and_step(self) -> None:
        """Support floating-point start and step values."""
        assert list(itertools.islice(G(0.5, 0.25), 4)) == pytest.approx([0.5, 0.75, 1.0, 1.25])


class TestIntegration:
    """Tests for combining iterator helpers with placeholders and generators."""

    def test_maps_composed_placeholder_over_range(self) -> None:
        """Apply a composed placeholder expression over a range."""
        assert list(M(X(N + 1, N * 2), R(5))) == [2, 4, 6, 8, 10]

    def test_maps_placeholder_over_infinite_generator(self) -> None:
        """Apply a placeholder expression over a bounded slice of G."""
        assert list(itertools.islice(M(N * 2, G(1, 2)), 4)) == [2, 6, 10, 14]

    def test_maps_composed_placeholder_over_infinite_generator(self) -> None:
        """Apply a composed placeholder expression over a slice of G."""
        result = M(X(N * 2, N - 1), G(1, 2))
        assert list(itertools.islice(result, 4)) == [1, 5, 9, 13]
