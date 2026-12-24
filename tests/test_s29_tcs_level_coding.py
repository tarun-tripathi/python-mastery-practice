"""Tests for section 29: TCS-Level Coding."""
import pytest

from helpers import load, verify

mod = load("s29_tcs_level_coding")

Q1_CASES = [
    (([],), 0),
    (([5],), 1),
    (([5, 5, 5],), 1),
    (([1, 2, 3],), 3),
    (([3, 2, 1],), 1),
    (([7, 4, 8, 2, 9],), 3),
]


@pytest.mark.parametrize("args, expected", Q1_CASES)
def test_q01_count_leaders(args, expected):
    verify(mod.count_leaders, args, expected)

Q2_CASES = [
    (([], 1, 100), 0),
    (([5, 2, 3, 7], 12, 200), 600),
    (([5, 2, 3, 7], 13, 200), 200),
    (([0], 1, 50), 50),
    (([2, 4], 2, 100), 0),
]


@pytest.mark.parametrize("args, expected", Q2_CASES)
def test_q02_total_fine(args, expected):
    verify(mod.total_fine, args, expected)

Q3_CASES = [
    (('',), 0),
    (('*',), 1),
    (('#',), -1),
    (('###***',), 0),
    (('***#',), 2),
    (('#*##',), -2),
]


@pytest.mark.parametrize("args, expected", Q3_CASES)
def test_q03_star_hash(args, expected):
    verify(mod.star_hash, args, expected)

Q4_CASES = [
    ((1,), 0),
    ((2,), 1),
    ((5,), 2),
    ((7,), 0),
    ((8,), 7),
    ((10,), 5),
    ((1023,), 0),
    ((1024,), 1023),
]


@pytest.mark.parametrize("args, expected", Q4_CASES)
def test_q04_toggle_bits(args, expected):
    verify(mod.toggle_bits, args, expected)

Q5_CASES = [
    (([],), -1),
    (([5],), 0),
    (([1, 2],), -1),
    (([1, 0, 1],), 1),
    (([-7, 1, 5, 2, -4, 3, 0],), 3),
    (([0, 0, 0],), 0),
]


@pytest.mark.parametrize("args, expected", Q5_CASES)
def test_q05_equilibrium(args, expected):
    verify(mod.equilibrium, args, expected)

Q6_CASES = [
    (([], 5), [-1]),
    (([5], 5), [0, 0]),
    (([1, 4, 20, 3, 10, 5], 33), [2, 4]),
    (([1, 2, 3], 6), [0, 2]),
    (([1, 2, 3], 7), [-1]),
    (([4, 2, 2], 4), [0, 0]),
]


@pytest.mark.parametrize("args, expected", Q6_CASES)
def test_q06_subarray_sum(args, expected):
    verify(mod.subarray_sum, args, expected)

Q7_CASES = [
    (([],), []),
    (([0],), [0]),
    (([2, 1, 0],), [0, 1, 2]),
    (([1, 1, 1],), [1, 1, 1]),
    (([2, 0, 2, 1, 1, 0],), [0, 0, 1, 1, 2, 2]),
    (([2, 1, 0, 2, 1, 0, 0, 1],), [0, 0, 0, 1, 1, 1, 2, 2]),
]


@pytest.mark.parametrize("args, expected", Q7_CASES)
def test_q07_sort_012(args, expected):
    verify(mod.sort_012, args, expected)

Q8_CASES = [
    (([5],), 5),
    (([-5],), -5),
    (([2, 3, -2, 4],), 6),
    (([-2, 0, -1],), 0),
    (([-2, 3, -4],), 24),
    (([-2, 1, -3, 4, -1, 2, 1, -5, 4],), 960),
    (([-3, -1, -2],), 3),
]


@pytest.mark.parametrize("args, expected", Q8_CASES)
def test_q08_max_product(args, expected):
    verify(mod.max_product, args, expected)

Q9_CASES = [
    (([],), -1),
    (([1],), 1),
    (([1, 2],), -1),
    (([2, 2, 1],), 2),
    (([1, 2, 3],), -1),
    (([3, 3, 4, 2, 4, 4, 2, 4, 4],), 4),
    (([1, 1, 2, 2],), -1),
]


@pytest.mark.parametrize("args, expected", Q9_CASES)
def test_q09_majority(args, expected):
    verify(mod.majority, args, expected)

Q10_CASES = [
    (([5],), 5),
    (([-5],), -5),
    (([2, 3, -2, 4],), 7),
    (([-2, 0, -1],), 0),
    (([-2, 3, -4],), 3),
    (([-2, 1, -3, 4, -1, 2, 1, -5, 4],), 6),
    (([-3, -1, -2],), -1),
]


@pytest.mark.parametrize("args, expected", Q10_CASES)
def test_q10_max_subarray(args, expected):
    verify(mod.max_subarray, args, expected)

Q11_CASES = [
    (([], 5), []),
    (([5], 5), []),
    (([2, 7, 11, 15], 9), [0, 1]),
    (([3, 3], 6), [0, 1]),
    (([1, 2, 3], 7), []),
    (([-1, 1], 0), [0, 1]),
]


@pytest.mark.parametrize("args, expected", Q11_CASES)
def test_q11_two_sum(args, expected):
    verify(mod.two_sum, args, expected)

Q12_CASES = [
    (('',), True),
    (('()',), True),
    (('(',), False),
    ((')(',), False),
    (('{[()]}',), True),
    (('([)]',), False),
    (('(()',), False),
]


@pytest.mark.parametrize("args, expected", Q12_CASES)
def test_q12_balanced(args, expected):
    verify(mod.balanced, args, expected)

Q13_CASES = [
    (([], 1), -1),
    (([1], 1), 0),
    (([1, 3, 5, 7, 9], 1), 0),
    (([1, 3, 5, 7, 9], 9), 4),
    (([1, 3, 5, 7, 9], 7), 3),
    (([1, 3, 5, 7, 9], 4), -1),
]


@pytest.mark.parametrize("args, expected", Q13_CASES)
def test_q13_binary_search(args, expected):
    verify(mod.binary_search, args, expected)

Q14_CASES = [
    (([],), 0),
    (([3],), 0),
    (([1, 2, 3],), 0),
    (([3, 0, 3],), 3),
    (([4, 2, 0, 3, 2, 5],), 9),
    (([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1],), 6),
]


@pytest.mark.parametrize("args, expected", Q14_CASES)
def test_q14_trap_water(args, expected):
    verify(mod.trap_water, args, expected)

Q15_CASES = [
    (('',), 0),
    (('a',), 1),
    (('bbbbb',), 1),
    (('abba',), 2),
    (('pwwkew',), 3),
    (('abcabcbb',), 3),
    (('abcdef',), 6),
]


@pytest.mark.parametrize("args, expected", Q15_CASES)
def test_q15_longest_unique(args, expected):
    verify(mod.longest_unique, args, expected)

Q16_CASES = [
    (([],), []),
    (([[1, 2]],), [[1, 2]]),
    (([[1, 4], [4, 5]],), [[1, 5]]),
    (([[5, 6], [1, 2]],), [[1, 2], [5, 6]]),
    (([[1, 10], [2, 3]],), [[1, 10]]),
    (([[1, 3], [2, 6], [8, 10], [15, 18]],), [[1, 6], [8, 10], [15, 18]]),
]


@pytest.mark.parametrize("args, expected", Q16_CASES)
def test_q16_merge_intervals(args, expected):
    verify(mod.merge_intervals, args, expected)

Q17_CASES = [
    (('a', 'a'), 'a'),
    (('a', 'aa'), ''),
    (('abc', 'd'), ''),
    (('aa', 'aa'), 'aa'),
    (('ADOBECODEBANC', 'ABC'), 'BANC'),
]


@pytest.mark.parametrize("args, expected", Q17_CASES)
def test_q17_min_window(args, expected):
    verify(mod.min_window, args, expected)

Q18_CASES = [
    (([1], 0), 0),
    (([2], 3), -1),
    (([1, 2, 5], 11), 3),
    (([1, 3, 4], 6), 2),
    (([5, 10], 15), 2),
    (([2, 5], 1), -1),
]


@pytest.mark.parametrize("args, expected", Q18_CASES)
def test_q18_min_coins(args, expected):
    verify(mod.min_coins, args, expected)

Q19_CASES = [
    (([],), []),
    (([1],), [-1]),
    (([4, 5, 2, 25],), [5, 25, 25, -1]),
    (([5, 4, 3],), [-1, -1, -1]),
    (([1, 2, 3],), [2, 3, -1]),
    (([2, 2, 3],), [3, 3, -1]),
]


@pytest.mark.parametrize("args, expected", Q19_CASES)
def test_q19_next_greater(args, expected):
    verify(mod.next_greater, args, expected)

Q20_CASES = [
    (([],), 0),
    (([1],), 1),
    (([3, 2, 1],), 1),
    (([7, 7, 7],), 1),
    (([1, 2, 3],), 3),
    (([10, 9, 2, 5, 3, 7, 101, 18],), 4),
]


@pytest.mark.parametrize("args, expected", Q20_CASES)
def test_q20_longest_increasing(args, expected):
    verify(mod.longest_increasing, args, expected)
