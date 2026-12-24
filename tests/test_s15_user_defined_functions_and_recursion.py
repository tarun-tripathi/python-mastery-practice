"""Tests for section 15: User-Defined Functions and Recursion."""
import pytest

from helpers import load, verify

mod = load("s15_user_defined_functions_and_recursion")

Q7_CASES = [
    ((), 0),
    ((5,), 5),
    ((1, 2, 3), 6),
    ((-1, 1), 0),
    ((1, 2, 3, 4, 5, 6), 21),
]


@pytest.mark.parametrize("args, expected", Q7_CASES)
def test_q07_add_all(args, expected):
    verify(mod.add_all, args, expected)

Q9_CASES = [
    ((0, 0), (0, 0, 0)),
    ((1, 2), (3, -1, 2)),
    ((5, -3), (2, 8, -15)),
    ((1000000, 1000000), (2000000, 0, 1000000000000)),
]


@pytest.mark.parametrize("args, expected", Q9_CASES)
def test_q09_sum_diff_product(args, expected):
    verify(mod.sum_diff_product, args, expected)

Q16_CASES = [
    ((0, 5), 0),
    ((1, 5), 5),
    ((3, 5), 15),
    ((-2, 4), -8),
]


@pytest.mark.parametrize("args, expected", Q16_CASES)
def test_q16_make_multiplier(args, expected):
    verify(lambda n, x: mod.make_multiplier(n)(x), args, expected)

Q17_CASES = [
    ((-1,), None),
    ((0,), 1),
    ((1,), 1),
    ((5,), 120),
    ((10,), 3628800),
]


@pytest.mark.parametrize("args, expected", Q17_CASES)
def test_q17_rec_factorial(args, expected):
    verify(mod.rec_factorial, args, expected)

Q18_CASES = [
    ((0,), []),
    ((1,), [0]),
    ((2,), [0, 1]),
    ((7,), [0, 1, 1, 2, 3, 5, 8]),
    ((15,), [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377]),
]


@pytest.mark.parametrize("args, expected", Q18_CASES)
def test_q18_rec_fib_series(args, expected):
    verify(mod.rec_fib_series, args, expected)

Q19_CASES = [
    ((0,), 0),
    ((5,), 5),
    ((10,), 1),
    ((999,), 27),
    ((123456,), 21),
]


@pytest.mark.parametrize("args, expected", Q19_CASES)
def test_q19_rec_digit_sum(args, expected):
    verify(mod.rec_digit_sum, args, expected)

Q20_CASES = [
    (('',), ''),
    (('a',), 'a'),
    (('ab',), 'ba'),
    (('hello',), 'olleh'),
    (('madam',), 'madam'),
    (('A b1',), '1b A'),
]


@pytest.mark.parametrize("args, expected", Q20_CASES)
def test_q20_rec_reverse(args, expected):
    verify(mod.rec_reverse, args, expected)

Q21_CASES = [
    (('',), True),
    (('a',), True),
    (('aa',), True),
    (('ab',), False),
    (('madam',), True),
    (('python',), False),
]


@pytest.mark.parametrize("args, expected", Q21_CASES)
def test_q21_rec_is_palindrome(args, expected):
    verify(mod.rec_is_palindrome, args, expected)

Q22_CASES = [
    ((0, 0), 1),
    ((2, 0), 1),
    ((2, 1), 2),
    ((2, 10), 1024),
    ((3, 7), 2187),
    ((-2, 5), -32),
]


@pytest.mark.parametrize("args, expected", Q22_CASES)
def test_q22_fast_power(args, expected):
    verify(mod.fast_power, args, expected)

Q23_CASES = [
    (([],), []),
    (([1],), [1]),
    (([[]],), []),
    (([1, [2, [3, 4]], 5],), [1, 2, 3, 4, 5]),
    (([[[1]], [2, []]],), [1, 2]),
]


@pytest.mark.parametrize("args, expected", Q23_CASES)
def test_q23_flatten(args, expected):
    verify(mod.flatten, args, expected)

Q24_CASES = [
    ((0,), 0),
    ((1,), 1),
    ((2,), 1),
    ((10,), 55),
    ((50,), 12586269025),
    ((90,), 2880067194370816120),
]


@pytest.mark.parametrize("args, expected", Q24_CASES)
def test_q24_memo_fib(args, expected):
    verify(mod.memo_fib, args, expected)

Q26_CASES = [
    ((0,), []),
    ((1,), [1, 1]),
    ((2,), [1, 2, 2, 1]),
    ((5,), [1, 2, 3, 4, 5, 5, 4, 3, 2, 1]),
]


@pytest.mark.parametrize("args, expected", Q26_CASES)
def test_q26_up_and_down(args, expected):
    verify(mod.up_and_down, args, expected)
