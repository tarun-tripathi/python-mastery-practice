"""Tests for section 12: Nested Loops and Matrices."""
import pytest

from helpers import load, verify

mod = load("s12_nested_loops_and_matrices")

Q1_CASES = [
    ((0,), []),
    ((1,), []),
    ((2,), [2]),
    ((10,), [2, 3, 5, 7]),
    ((30,), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]),
]


@pytest.mark.parametrize("args, expected", Q1_CASES)
def test_q01_primes_up_to(args, expected):
    verify(mod.primes_up_to, args, expected)

Q2_CASES = [
    ((1,), []),
    ((6,), [6]),
    ((28,), [6, 28]),
    ((100,), [6, 28]),
    ((500,), [6, 28, 496]),
]


@pytest.mark.parametrize("args, expected", Q2_CASES)
def test_q02_perfects_up_to(args, expected):
    verify(mod.perfects_up_to, args, expected)

Q3_CASES = [
    ((0,), []),
    ((1,), [1]),
    ((3,), [1, 2, 6]),
    ((6,), [1, 2, 6, 24, 120, 720]),
]


@pytest.mark.parametrize("args, expected", Q3_CASES)
def test_q03_factorials_up_to(args, expected):
    verify(mod.factorials_up_to, args, expected)

Q4_CASES = [
    ((0,), {}),
    ((1,), {1: [1]}),
    ((4,), {1: [1], 2: [1, 2], 3: [1, 3], 4: [1, 2, 4]}),
    ((6,), {1: [1], 2: [1, 2], 3: [1, 3], 4: [1, 2, 4], 5: [1, 5], 6: [1, 2, 3, 6]}),
]


@pytest.mark.parametrize("args, expected", Q4_CASES)
def test_q04_divisor_map(args, expected):
    verify(mod.divisor_map, args, expected)

Q5_CASES = [
    ((1,), []),
    ((2,), [(1, 1)]),
    ((3,), [(1, 2)]),
    ((6,), [(1, 5), (2, 4), (3, 3)]),
    ((7,), [(1, 6), (2, 5), (3, 4)]),
]


@pytest.mark.parametrize("args, expected", Q5_CASES)
def test_q05_sum_pairs(args, expected):
    verify(mod.sum_pairs, args, expected)

Q6_CASES = [
    (('',), {}),
    (('a',), {'a': 1}),
    (('banana',), {'b': 1, 'a': 3, 'n': 2}),
    (('Hello World',), {'H': 1, 'e': 1, 'l': 3, 'o': 2, ' ': 1, 'W': 1, 'r': 1, 'd': 1}),
    (('Aa Bb',), {'A': 1, 'a': 1, ' ': 1, 'B': 1, 'b': 1}),
]


@pytest.mark.parametrize("args, expected", Q6_CASES)
def test_q06_nested_char_count(args, expected):
    verify(mod.nested_char_count, args, expected)

Q7_CASES = [
    (([[1]], [[2]]), [[3]]),
    (([[1, 2], [3, 4]], [[5, 6], [7, 8]]), [[6, 8], [10, 12]]),
    (([[0, -1, 2]], [[1, 1, -2]]), [[1, 0, 0]]),
    (([[1], [2]], [[3], [4]]), [[4], [6]]),
]


@pytest.mark.parametrize("args, expected", Q7_CASES)
def test_q07_add_matrices(args, expected):
    verify(mod.add_matrices, args, expected)

Q8_CASES = [
    (([[1]],), [[1]]),
    (([[1, 2, 3]],), [[1], [2], [3]]),
    (([[1], [2]],), [[1, 2]]),
    (([[1, 2], [3, 4]],), [[1, 3], [2, 4]]),
    (([[1, 2, 3], [4, 5, 6]],), [[1, 4], [2, 5], [3, 6]]),
    (([[-5, -2], [-9, -1]],), [[-5, -9], [-2, -1]]),
]


@pytest.mark.parametrize("args, expected", Q8_CASES)
def test_q08_transpose(args, expected):
    verify(mod.transpose, args, expected)

Q9_CASES = [
    (([[2]], [[3]]), [[6]]),
    (([[1, 2], [3, 4]], [[5, 6], [7, 8]]), [[19, 22], [43, 50]]),
    (([[1, 2, 3]], [[1], [2], [3]]), [[14]]),
    (([[1], [2]], [[3, 4]]), [[3, 4], [6, 8]]),
    (([[1, 2]], [[1, 2]]), None),
]


@pytest.mark.parametrize("args, expected", Q9_CASES)
def test_q09_multiply_matrices(args, expected):
    verify(mod.multiply_matrices, args, expected)

Q10_CASES = [
    (([[1]],), ([1], [1])),
    (([[1, 2, 3]],), ([6], [1, 2, 3])),
    (([[1], [2]],), ([1, 2], [3])),
    (([[1, 2], [3, 4]],), ([3, 7], [4, 6])),
    (([[1, 2, 3], [4, 5, 6]],), ([6, 15], [5, 7, 9])),
    (([[-5, -2], [-9, -1]],), ([-7, -10], [-14, -3])),
]


@pytest.mark.parametrize("args, expected", Q10_CASES)
def test_q10_row_col_sums(args, expected):
    verify(mod.row_col_sums, args, expected)

Q11_CASES = [
    (([[1]],), 1),
    (([[1, 2, 3]],), 3),
    (([[1], [2]],), 2),
    (([[1, 2], [3, 4]],), 4),
    (([[1, 2, 3], [4, 5, 6]],), 6),
    (([[-5, -2], [-9, -1]],), -1),
]


@pytest.mark.parametrize("args, expected", Q11_CASES)
def test_q11_matrix_max(args, expected):
    verify(mod.matrix_max, args, expected)

Q12_CASES = [
    (([[5]],), 5),
    (([[1, 2], [3, 4]],), 10),
    (([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), 25),
    (([[1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1]],), 8),
]


@pytest.mark.parametrize("args, expected", Q12_CASES)
def test_q12_diagonal_sum(args, expected):
    verify(mod.diagonal_sum, args, expected)

Q13_CASES = [
    (([[5]],), [[5]]),
    (([[1, 2], [3, 4]],), [[3, 1], [4, 2]]),
    (([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), [[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
    (([[1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1]],), [[1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1]]),
]


@pytest.mark.parametrize("args, expected", Q13_CASES)
def test_q13_rotate_matrix(args, expected):
    verify(mod.rotate_matrix, args, expected)

Q14_CASES = [
    (([[1]],), [1]),
    (([[1, 2, 3]],), [1, 2, 3]),
    (([[1], [2]],), [1, 2]),
    (([[1, 2], [3, 4]],), [1, 2, 4, 3]),
    (([[1, 2, 3], [4, 5, 6]],), [1, 2, 3, 6, 5, 4]),
    (([[-5, -2], [-9, -1]],), [-5, -2, -1, -9]),
    (([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), [1, 2, 3, 6, 9, 8, 7, 4, 5]),
    (([[1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1]],), [1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 1]),
]


@pytest.mark.parametrize("args, expected", Q14_CASES)
def test_q14_spiral(args, expected):
    verify(mod.spiral, args, expected)
