"""Tests for section 10: Tuples and Sets."""
import pytest

from helpers import load, verify

mod = load("s10_tuples_and_sets")

Q3_CASES = [
    ((1, 2), (2, 1)),
    ((0, 0), (0, 0)),
    (('x', 'y'), ('y', 'x')),
    ((None, 5), (5, None)),
]


@pytest.mark.parametrize("args, expected", Q3_CASES)
def test_q03_swap(args, expected):
    verify(mod.swap, args, expected)

Q4_CASES = [
    (([1, 2],), (1, [], 2)),
    (([1, 2, 3],), (1, [2], 3)),
    (([1, 2, 3, 4, 5],), (1, [2, 3, 4], 5)),
    ((['a', 'b', 'c'],), ('a', ['b'], 'c')),
]


@pytest.mark.parametrize("args, expected", Q4_CASES)
def test_q04_split_ends(args, expected):
    verify(mod.split_ends, args, expected)

Q7_CASES = [
    (((5,),), (5, 5)),
    (((1, 2, 3),), (3, 1)),
    (((-4, 0, -9),), (0, -9)),
    (((7, 7, 7),), (7, 7)),
]


@pytest.mark.parametrize("args, expected", Q7_CASES)
def test_q07_max_min(args, expected):
    verify(mod.max_min, args, expected)

Q8_CASES = [
    (([('A', 0)],), 'A'),
    (([('A', 50), ('B', 90)],), 'B'),
    (([('A', 90), ('B', 90)],), 'A'),
    (([('A', -1), ('B', -5), ('C', 3)],), 'C'),
]


@pytest.mark.parametrize("args, expected", Q8_CASES)
def test_q08_topper(args, expected):
    verify(mod.topper, args, expected)

Q9_CASES = [
    (([],), []),
    (([1],), [1]),
    (([1, 1, 1],), [1]),
    (([1, 2, 3],), [1, 2, 3]),
    (([1, 2, 2, 3, 1, 4, 3],), [1, 2, 3, 4]),
    (([1, 2, 2, 3, 1, 4, 3, 3],), [1, 2, 3, 4]),
]


@pytest.mark.parametrize("args, expected", Q9_CASES)
def test_q09_unique_sorted(args, expected):
    verify(mod.unique_sorted, args, expected)

Q10_CASES = [
    ((set(), set()), (set(), set(), set(), set())),
    (({1}, set()), ({1}, set(), {1}, {1})),
    (({1, 2, 3}, {3, 4}), ({1, 2, 3, 4}, {3}, {1, 2}, {1, 2, 4})),
    (({1, 2}, {1, 2}), ({1, 2}, {1, 2}, set(), set())),
    (({1, 2}, {3, 4}), ({1, 2, 3, 4}, set(), {1, 2}, {1, 2, 3, 4})),
]


@pytest.mark.parametrize("args, expected", Q10_CASES)
def test_q10_set_operations(args, expected):
    verify(mod.set_operations, args, expected)

Q11_CASES = [
    ((set(), set()), True),
    (({1}, set()), False),
    (({1, 2, 3}, {3, 4}), False),
    (({1, 2}, {1, 2}), True),
    (({1, 2}, {3, 4}), False),
]


@pytest.mark.parametrize("args, expected", Q11_CASES)
def test_q11_is_subset(args, expected):
    verify(mod.is_subset, args, expected)

Q12_CASES = [
    (('',), False),
    (('abc',), False),
    (('abcdefghijklmnopqrstuvwxy',), False),
    (('The quick brown fox jumps over the lazy dog',), True),
    (('Pack my box with five dozen liquor jugs!',), True),
]


@pytest.mark.parametrize("args, expected", Q12_CASES)
def test_q12_is_pangram(args, expected):
    verify(mod.is_pangram, args, expected)

Q13_CASES = [
    (([], 5), False),
    (([5], 5), False),
    (([2, 7, 11, 15], 9), True),
    (([3, 3], 6), True),
    (([1, 2, 3], 7), False),
    (([-1, 1], 0), True),
]


@pytest.mark.parametrize("args, expected", Q13_CASES)
def test_q13_has_pair(args, expected):
    verify(mod.has_pair, args, expected)
