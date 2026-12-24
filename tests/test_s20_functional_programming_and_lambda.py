"""Tests for section 20: Functional Programming and Lambda."""
import pytest

from helpers import load, verify

mod = load("s20_functional_programming_and_lambda")

Q1_CASES = [
    ((-3,), -27),
    ((0,), 0),
    ((1,), 1),
    ((3,), 27),
    ((10,), 1000),
]


@pytest.mark.parametrize("args, expected", Q1_CASES)
def test_q01_cube(args, expected):
    verify(mod.cube, args, expected)

Q2_CASES = [
    ((-5,), 'negative'),
    ((0,), 'zero'),
    ((0.1,), 'positive'),
    ((7,), 'positive'),
]


@pytest.mark.parametrize("args, expected", Q2_CASES)
def test_q02_sign_of(args, expected):
    verify(mod.sign_of, args, expected)

Q3_CASES = [
    ((-1, 1), -1),
    ((0, 0), 0),
    ((7, 8), 7),
    ((8, 7), 7),
]


@pytest.mark.parametrize("args, expected", Q3_CASES)
def test_q03_smaller(args, expected):
    verify(mod.smaller, args, expected)

Q4_CASES = [
    ((0, 5), 0),
    ((1, 1), 1),
    ((10, 50), 500),
    ((2.5, 4), 10.0),
]


@pytest.mark.parametrize("args, expected", Q4_CASES)
def test_q04_rect_area(args, expected):
    verify(mod.rect_area, args, expected)

Q5_CASES = [
    ((0, 5, 1), 0.0),
    ((100, 3, 2), 6.0),
    ((1000, 7.5, 4), 300.0),
]


@pytest.mark.parametrize("args, expected", Q5_CASES)
def test_q05_simple_interest(args, expected):
    verify(mod.simple_interest, args, expected)

Q6_CASES = [
    (('',), False),
    (('apple',), True),
    (('Egg',), True),
    (('banana',), False),
    (('1a',), False),
]


@pytest.mark.parametrize("args, expected", Q6_CASES)
def test_q06_starts_vowel(args, expected):
    verify(mod.starts_vowel, args, expected)

Q7_CASES = [
    (([],), []),
    (([('A', 1)],), [('A', 1)]),
    (([('A', 90), ('B', 10), ('C', 50)],), [('B', 10), ('C', 50), ('A', 90)]),
]


@pytest.mark.parametrize("args, expected", Q7_CASES)
def test_q07_sort_by_marks(args, expected):
    verify(mod.sort_by_marks, args, expected)

Q8_CASES = [
    (([],), []),
    (([5],), []),
    (([1, 2, 3, 4, 5],), [4, 16]),
    (([-3, 0, 7, -8],), [0, 64]),
    (([2, 2, 2],), [4, 4, 4]),
    (([10, 20, 30, 40],), [100, 400, 900, 1600]),
]


@pytest.mark.parametrize("args, expected", Q8_CASES)
def test_q08_even_squares_fn(args, expected):
    verify(mod.even_squares_fn, args, expected)

Q9_CASES = [
    (([],), []),
    (([0],), [32.0]),
    (([100, -40],), [212.0, -40.0]),
    (([37],), [98.6]),
]


@pytest.mark.parametrize("args, expected", Q9_CASES)
def test_q09_to_fahrenheit(args, expected):
    verify(mod.to_fahrenheit, args, expected)

Q10_CASES = [
    (([],), []),
    ((['Amit'],), []),
    ((['Priya', 'Raj', 'Tarun'],), ['Priya', 'Tarun']),
]


@pytest.mark.parametrize("args, expected", Q10_CASES)
def test_q10_long_names(args, expected):
    verify(mod.long_names, args, expected)

Q11_CASES = [
    (([5],), (5, 5, 5)),
    (([1, 2, 3, 4],), (10, 24, 4)),
    (([-1, -2],), (-3, 2, -1)),
    (([0, 9],), (9, 0, 9)),
]


@pytest.mark.parametrize("args, expected", Q11_CASES)
def test_q11_reduce_stats(args, expected):
    verify(mod.reduce_stats, args, expected)

Q12_CASES = [
    (([], []), []),
    (([1], [2]), [3]),
    (([1, 2], [3, 4]), [4, 6]),
    (([1, 2, 3], [4, 5, 6]), [5, 7, 9]),
    (([-1, 0, 5], [1, 0, -5]), [0, 0, 0]),
]


@pytest.mark.parametrize("args, expected", Q12_CASES)
def test_q12_add_pairs(args, expected):
    verify(mod.add_pairs, args, expected)
