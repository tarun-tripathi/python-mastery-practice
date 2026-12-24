"""Tests for section 23: Iterators and Generators."""
import itertools

import pytest

from helpers import load, verify

mod = load("s23_iterators_and_generators")

Q5_CASES = [
    ((0,), []),
    ((1,), [1]),
    ((3,), [1]),
    ((4,), [1, 4]),
    ((30,), [1, 4, 9, 16, 25]),
]


@pytest.mark.parametrize("args, expected", Q5_CASES)
def test_q05_squares_up_to(args, expected):
    verify(lambda n: list(mod.squares_up_to(n)), args, expected)

Q7_CASES = [
    ((0,), []),
    ((1,), [0]),
    ((10,), [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]),
]


@pytest.mark.parametrize("args, expected", Q7_CASES)
def test_q07_fib_forever(args, expected):
    verify(lambda n: list(itertools.islice(mod.fib_forever(), n)), args, expected)
