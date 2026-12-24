"""Tests for section 21: Comprehensions and Generator Expressions."""
import pytest

from helpers import load, verify

mod = load("s21_comprehensions_and_generator_expressions")

Q1_CASES = [
    ((0,), []),
    ((1,), []),
    ((2,), [4]),
    ((20,), [4, 16, 36, 64, 100, 144, 196, 256, 324, 400]),
]


@pytest.mark.parametrize("args, expected", Q1_CASES)
def test_q01_comp_even_squares(args, expected):
    verify(mod.comp_even_squares, args, expected)

Q2_CASES = [
    (([],), []),
    (([5],), ['odd']),
    (([1, 2, 3, 4, 5],), ['odd', 'even', 'odd', 'even', 'odd']),
    (([-3, 0, 7, -8],), ['odd', 'even', 'odd', 'even']),
    (([2, 2, 2],), ['even', 'even', 'even']),
    (([10, 20, 30, 40],), ['even', 'even', 'even', 'even']),
]


@pytest.mark.parametrize("args, expected", Q2_CASES)
def test_q02_label_parity(args, expected):
    verify(mod.label_parity, args, expected)

Q3_CASES = [
    (([],), []),
    (([[]],), []),
    (([[1]],), [1]),
    (([[1, 2], [3, 4]],), [1, 2, 3, 4]),
    (([[1], [], [2, 3]],), [1, 2, 3]),
]


@pytest.mark.parametrize("args, expected", Q3_CASES)
def test_q03_comp_flatten(args, expected):
    verify(mod.comp_flatten, args, expected)

Q4_CASES = [
    ((0,), []),
    ((1,), [1]),
    ((2,), [1, 4]),
    ((5,), [1, 4, 9, 16, 25]),
    ((10,), [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]),
]


@pytest.mark.parametrize("args, expected", Q4_CASES)
def test_q04_comp_squares(args, expected):
    verify(mod.comp_squares, args, expected)

Q5_CASES = [
    ((0, 3), []),
    ((1, 1), [(0, 0)]),
    ((2, 3), [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]),
    ((3, 0), []),
]


@pytest.mark.parametrize("args, expected", Q5_CASES)
def test_q05_index_pairs(args, expected):
    verify(mod.index_pairs, args, expected)

Q6_CASES = [
    (([], [1]), []),
    (([1], [1]), []),
    (([1, 2], [2, 3]), [(1, 2), (1, 3), (2, 3)]),
]


@pytest.mark.parametrize("args, expected", Q6_CASES)
def test_q06_different_pairs(args, expected):
    verify(mod.different_pairs, args, expected)

Q7_CASES = [
    (([], [1]), []),
    (([1], [1]), ['odd']),
    (([1, 2], [3, 4]), ['odd', 'even', 'even', 'even']),
]


@pytest.mark.parametrize("args, expected", Q7_CASES)
def test_q07_product_labels(args, expected):
    verify(mod.product_labels, args, expected)

Q8_CASES = [
    (([],), set()),
    ((['a'],), {1}),
    ((['aa', 'bb'],), {2}),
    ((['a', 'bb', 'ccc', 'dd'],), {1, 2, 3}),
]


@pytest.mark.parametrize("args, expected", Q8_CASES)
def test_q08_unique_lengths(args, expected):
    verify(mod.unique_lengths, args, expected)

Q9_CASES = [
    ((0,), set()),
    ((2,), set()),
    ((3,), {3}),
    ((5,), {3, 5}),
    ((15,), {3, 5, 6, 9, 10, 12, 15}),
    ((30,), {3, 5, 6, 9, 10, 12, 15, 18, 20, 21, 24, 25, 27, 30}),
]


@pytest.mark.parametrize("args, expected", Q9_CASES)
def test_q09_multiples_3_or_5(args, expected):
    verify(mod.multiples_3_or_5, args, expected)

Q10_CASES = [
    (([],), set()),
    ((['a'],), {'a'}),
    ((['aa', 'bb'],), {'b', 'a'}),
    ((['a', 'bb', 'ccc', 'dd'],), {'b', 'a', 'c', 'd'}),
]


@pytest.mark.parametrize("args, expected", Q10_CASES)
def test_q10_all_chars(args, expected):
    verify(mod.all_chars, args, expected)

Q11_CASES = [
    (([],), {}),
    ((['a'],), {'a': 1}),
    ((['aa', 'bb'],), {'aa': 2, 'bb': 2}),
    ((['a', 'bb', 'ccc', 'dd'],), {'a': 1, 'bb': 2, 'ccc': 3, 'dd': 2}),
]


@pytest.mark.parametrize("args, expected", Q11_CASES)
def test_q11_comp_word_lengths(args, expected):
    verify(mod.comp_word_lengths, args, expected)

Q12_CASES = [
    (({}, 0), {}),
    (({'a': 1, 'b': 5}, 1), {5: 'b'}),
    (({'a': 1}, 1), {}),
    (({'a': 10, 'b': 20}, 0), {10: 'a', 20: 'b'}),
]


@pytest.mark.parametrize("args, expected", Q12_CASES)
def test_q12_invert_above(args, expected):
    verify(mod.invert_above, args, expected)

Q13_CASES = [
    ((0,), {}),
    ((1,), {1: {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9, 10: 10}}),
    ((3,), {1: {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9, 10: 10}, 2: {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18, 10: 20}, 3: {1: 3, 2: 6, 3: 9, 4: 12, 5: 15, 6: 18, 7: 21, 8: 24, 9: 27, 10: 30}}),
]


@pytest.mark.parametrize("args, expected", Q13_CASES)
def test_q13_nested_table(args, expected):
    verify(mod.nested_table, args, expected)

Q14_CASES = [
    ((0,), 0),
    ((1,), 1),
    ((2,), 5),
    ((5,), 55),
    ((10,), 385),
]


@pytest.mark.parametrize("args, expected", Q14_CASES)
def test_q14_sum_squares(args, expected):
    verify(mod.sum_squares, args, expected)

Q15_CASES = [
    (([], 0), None),
    (([1, 2, 3], 3), None),
    (([1, 2, 3], 0), 2),
    (([5, 5, 6], 5), 6),
    (([-3, -1, 0], -2), 0),
]


@pytest.mark.parametrize("args, expected", Q15_CASES)
def test_q15_first_even_above(args, expected):
    verify(mod.first_even_above, args, expected)

Q16_CASES = [
    (([],), []),
    (([[]],), []),
    (([[1]],), [1]),
    (([[1, 2], [3, 4]],), [1, 2, 3, 4]),
    (([[1], [], [2, 3]],), [1, 2, 3]),
]


@pytest.mark.parametrize("args, expected", Q16_CASES)
def test_q16_gen_flatten(args, expected):
    verify(mod.gen_flatten, args, expected)
