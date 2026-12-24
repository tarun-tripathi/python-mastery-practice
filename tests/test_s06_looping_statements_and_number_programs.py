"""Tests for section 6: Looping Statements and Number Programs."""
import pytest

from helpers import load, verify

mod = load("s06_looping_statements_and_number_programs")

Q1_CASES = [
    ((0,), []),
    ((1,), [1]),
    ((2,), [1, 2]),
    ((5,), [1, 2, 3, 4, 5]),
    ((10,), [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
]


@pytest.mark.parametrize("args, expected", Q1_CASES)
def test_q01_one_to_n(args, expected):
    verify(mod.one_to_n, args, expected)

Q2_CASES = [
    ((0,), []),
    ((1,), [1]),
    ((2,), [2, 1]),
    ((5,), [5, 4, 3, 2, 1]),
    ((10,), [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]),
]


@pytest.mark.parametrize("args, expected", Q2_CASES)
def test_q02_n_to_one(args, expected):
    verify(mod.n_to_one, args, expected)

Q3_CASES = [
    ((0,), []),
    ((1,), []),
    ((2,), [2]),
    ((5,), [2, 4]),
    ((10,), [2, 4, 6, 8, 10]),
]


@pytest.mark.parametrize("args, expected", Q3_CASES)
def test_q03_evens_up_to(args, expected):
    verify(mod.evens_up_to, args, expected)

Q4_CASES = [
    ((0,), 0),
    ((1,), 1),
    ((2,), 3),
    ((10,), 55),
    ((100,), 5050),
    ((10000,), 50005000),
]


@pytest.mark.parametrize("args, expected", Q4_CASES)
def test_q04_natural_sum(args, expected):
    verify(mod.natural_sum, args, expected)

Q5_CASES = [
    ((-3,), [-3, -6, -9, -12, -15, -18, -21, -24, -27, -30]),
    ((0,), [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]),
    ((1,), [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
    ((7,), [7, 14, 21, 28, 35, 42, 49, 56, 63, 70]),
    ((12,), [12, 24, 36, 48, 60, 72, 84, 96, 108, 120]),
]


@pytest.mark.parametrize("args, expected", Q5_CASES)
def test_q05_table(args, expected):
    verify(mod.table, args, expected)

Q6_CASES = [
    ((-3,), None),
    ((0,), 1),
    ((1,), 1),
    ((5,), 120),
    ((10,), 3628800),
    ((20,), 2432902008176640000),
]


@pytest.mark.parametrize("args, expected", Q6_CASES)
def test_q06_loop_factorial(args, expected):
    verify(mod.loop_factorial, args, expected)

Q7_CASES = [
    ((1,), [1]),
    ((2,), [1, 2]),
    ((9,), [1, 3, 9]),
    ((28,), [1, 2, 4, 7, 14, 28]),
    ((36,), [1, 2, 3, 4, 6, 9, 12, 18, 36]),
    ((97,), [1, 97]),
]


@pytest.mark.parametrize("args, expected", Q7_CASES)
def test_q07_get_factors(args, expected):
    verify(mod.get_factors, args, expected)

Q8_CASES = [
    ((0,), []),
    ((1,), [0]),
    ((2,), [0, 1]),
    ((3,), [0, 1, 1]),
    ((7,), [0, 1, 1, 2, 3, 5, 8]),
    ((15,), [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377]),
]


@pytest.mark.parametrize("args, expected", Q8_CASES)
def test_q08_fib_terms(args, expected):
    verify(mod.fib_terms, args, expected)

Q9_CASES = [
    ((0, 0), 1),
    ((0, 5), 0),
    ((5, 0), 1),
    ((2, 10), 1024),
    ((-2, 3), -8),
    ((-3, 2), 9),
    ((7, 1), 7),
]


@pytest.mark.parametrize("args, expected", Q9_CASES)
def test_q09_power(args, expected):
    verify(mod.power, args, expected)

Q10_CASES = [
    ((0, 5), 5),
    ((5, 0), 5),
    ((1, 9), 1),
    ((6, 12), 6),
    ((17, 13), 1),
    ((48, 180), 12),
]


@pytest.mark.parametrize("args, expected", Q10_CASES)
def test_q10_gcd(args, expected):
    verify(mod.gcd, args, expected)

Q11_CASES = [
    ((1, 1), 1),
    ((1, 9), 9),
    ((4, 6), 12),
    ((7, 13), 91),
    ((12, 12), 12),
    ((21, 6), 42),
]


@pytest.mark.parametrize("args, expected", Q11_CASES)
def test_q11_lcm(args, expected):
    verify(mod.lcm, args, expected)

Q12_CASES = [
    ((-4507,), 4),
    ((-9,), 1),
    ((0,), 1),
    ((7,), 1),
    ((10,), 2),
    ((105,), 3),
    ((1000,), 4),
    ((987654321,), 9),
]


@pytest.mark.parametrize("args, expected", Q12_CASES)
def test_q12_count_digits_of(args, expected):
    verify(mod.count_digits_of, args, expected)

Q13_CASES = [
    ((-4507,), 16),
    ((-9,), 9),
    ((0,), 0),
    ((7,), 7),
    ((10,), 1),
    ((105,), 6),
    ((1000,), 1),
    ((987654321,), 45),
]


@pytest.mark.parametrize("args, expected", Q13_CASES)
def test_q13_digit_sum(args, expected):
    verify(mod.digit_sum, args, expected)

Q14_CASES = [
    ((-4507,), 0),
    ((-9,), 9),
    ((0,), 0),
    ((7,), 7),
    ((10,), 0),
    ((105,), 0),
    ((1000,), 0),
    ((987654321,), 362880),
]


@pytest.mark.parametrize("args, expected", Q14_CASES)
def test_q14_digit_product(args, expected):
    verify(mod.digit_product, args, expected)

Q15_CASES = [
    ((0,), 0),
    ((7,), 7),
    ((10,), 1),
    ((123,), 321),
    ((1200,), 21),
    ((987654321,), 123456789),
]


@pytest.mark.parametrize("args, expected", Q15_CASES)
def test_q15_reverse_number(args, expected):
    verify(mod.reverse_number, args, expected)

Q16_CASES = [
    ((0,), True),
    ((7,), True),
    ((10,), False),
    ((11,), True),
    ((121,), True),
    ((123,), False),
    ((1221,), True),
    ((12321,), True),
    ((1000,), False),
]


@pytest.mark.parametrize("args, expected", Q16_CASES)
def test_q16_is_palindrome_number(args, expected):
    verify(mod.is_palindrome_number, args, expected)

Q17_CASES = [
    ((-4507,), 7),
    ((-9,), 9),
    ((0,), 0),
    ((7,), 7),
    ((10,), 1),
    ((105,), 5),
    ((1000,), 1),
    ((987654321,), 9),
]


@pytest.mark.parametrize("args, expected", Q17_CASES)
def test_q17_largest_digit(args, expected):
    verify(mod.largest_digit, args, expected)

Q18_CASES = [
    ((0,), -1),
    ((5,), -1),
    ((10,), 0),
    ((99,), -1),
    ((7777,), -1),
    ((52718,), 7),
    ((98989,), 8),
]


@pytest.mark.parametrize("args, expected", Q18_CASES)
def test_q18_second_largest_digit(args, expected):
    verify(mod.second_largest_digit, args, expected)

Q19_CASES = [
    ((0,), (1, 0)),
    ((1,), (0, 1)),
    ((2,), (1, 0)),
    ((1000,), (3, 1)),
    ((1357,), (0, 4)),
    ((123456,), (3, 3)),
]


@pytest.mark.parametrize("args, expected", Q19_CASES)
def test_q19_even_odd_digits(args, expected):
    verify(mod.even_odd_digits, args, expected)

Q20_CASES = [
    ((0,), '0'),
    ((1,), '1'),
    ((2,), '10'),
    ((5,), '101'),
    ((13,), '1101'),
    ((255,), '11111111'),
    ((1024,), '10000000000'),
]


@pytest.mark.parametrize("args, expected", Q20_CASES)
def test_q20_to_binary(args, expected):
    verify(mod.to_binary, args, expected)

Q21_CASES = [
    (('0',), 0),
    (('1',), 1),
    (('10',), 2),
    (('1101',), 13),
    (('0011',), 3),
    (('11111111',), 255),
]


@pytest.mark.parametrize("args, expected", Q21_CASES)
def test_q21_to_decimal(args, expected):
    verify(mod.to_decimal, args, expected)

Q22_CASES = [
    ((-7,), False),
    ((0,), False),
    ((1,), False),
    ((2,), True),
    ((3,), True),
    ((4,), False),
    ((9,), False),
    ((17,), True),
    ((25,), False),
    ((97,), True),
    ((7919,), True),
]


@pytest.mark.parametrize("args, expected", Q22_CASES)
def test_q22_is_prime(args, expected):
    verify(mod.is_prime, args, expected)

Q23_CASES = [
    ((0,), True),
    ((1,), True),
    ((10,), False),
    ((153,), True),
    ((370,), True),
    ((371,), True),
    ((407,), True),
    ((123,), False),
    ((9474,), True),
    ((9475,), False),
]


@pytest.mark.parametrize("args, expected", Q23_CASES)
def test_q23_is_armstrong(args, expected):
    verify(mod.is_armstrong, args, expected)

Q24_CASES = [
    ((0,), False),
    ((1,), False),
    ((6,), True),
    ((12,), False),
    ((28,), True),
    ((496,), True),
    ((500,), False),
    ((8128,), True),
]


@pytest.mark.parametrize("args, expected", Q24_CASES)
def test_q24_is_perfect(args, expected):
    verify(mod.is_perfect, args, expected)

Q25_CASES = [
    ((1,), True),
    ((2,), True),
    ((10,), False),
    ((123,), False),
    ((145,), True),
    ((40585,), True),
    ((40586,), False),
]


@pytest.mark.parametrize("args, expected", Q25_CASES)
def test_q25_is_strong(args, expected):
    verify(mod.is_strong, args, expected)

Q26_CASES = [
    ((0,), True),
    ((1,), True),
    ((5,), True),
    ((6,), True),
    ((7,), False),
    ((25,), True),
    ((76,), True),
    ((100,), False),
    ((376,), True),
]


@pytest.mark.parametrize("args, expected", Q26_CASES)
def test_q26_is_automorphic(args, expected):
    verify(mod.is_automorphic, args, expected)

Q27_CASES = [
    ((0,), True),
    ((1,), True),
    ((2,), False),
    ((8,), False),
    ((9,), True),
    ((10,), False),
    ((45,), False),
]


@pytest.mark.parametrize("args, expected", Q27_CASES)
def test_q27_is_neon(args, expected):
    verify(mod.is_neon, args, expected)

Q28_CASES = [
    ((1,), True),
    ((10,), True),
    ((11,), False),
    ((18,), True),
    ((19,), False),
    ((21,), True),
    ((1729,), True),
    ((1730,), False),
]


@pytest.mark.parametrize("args, expected", Q28_CASES)
def test_q28_is_harshad(args, expected):
    verify(mod.is_harshad, args, expected)

Q29_CASES = [
    ((1,), True),
    ((2,), False),
    ((4,), False),
    ((7,), True),
    ((10,), True),
    ((19,), True),
    ((100,), True),
    ((116,), False),
]


@pytest.mark.parametrize("args, expected", Q29_CASES)
def test_q29_is_happy(args, expected):
    verify(mod.is_happy, args, expected)

Q30_CASES = [
    ((1, 6), None),
    ((1, 7), 7),
    ((8, 13), None),
    ((8, 100), 14),
    ((14, 14), 14),
    ((10, 5), None),
]


@pytest.mark.parametrize("args, expected", Q30_CASES)
def test_q30_first_multiple_of_7(args, expected):
    verify(mod.first_multiple_of_7, args, expected)

Q31_CASES = [
    ((0,), []),
    ((1,), [1]),
    ((3,), [1, 2]),
    ((10,), [1, 2, 4, 5, 7, 8, 10]),
    ((20,), [1, 2, 4, 5, 7, 8, 10, 11, 13, 14, 16, 17, 19, 20]),
]


@pytest.mark.parametrize("args, expected", Q31_CASES)
def test_q31_skip_threes(args, expected):
    verify(mod.skip_threes, args, expected)

Q33_CASES = [
    ((-7,), False),
    ((0,), False),
    ((1,), False),
    ((2,), True),
    ((3,), True),
    ((4,), False),
    ((9,), False),
    ((17,), True),
    ((25,), False),
    ((97,), True),
    ((7919,), True),
]


@pytest.mark.parametrize("args, expected", Q33_CASES)
def test_q33_prime_for_else(args, expected):
    verify(mod.prime_for_else, args, expected)

Q34_CASES = [
    (([], 1), False),
    (([1], 1), True),
    (([1, 2, 3], 3), True),
    (([1, 2, 3], 4), False),
    ((['a'], 'b'), False),
]


@pytest.mark.parametrize("args, expected", Q34_CASES)
def test_q34_while_search(args, expected):
    verify(mod.while_search, args, expected)

Q35_CASES = [
    ((), [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [2, 4, 6, 8, 10, 12, 14, 16, 18, 20], [3, 6, 9, 12, 15, 18, 21, 24, 27, 30], [4, 8, 12, 16, 20, 24, 28, 32, 36, 40], [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]]),
]


@pytest.mark.parametrize("args, expected", Q35_CASES)
def test_q35_tables_1_to_5(args, expected):
    verify(mod.tables_1_to_5, args, expected)

Q36_CASES = [
    ((1,), '*'),
    ((2,), '*\n**'),
    ((5,), '*\n**\n***\n****\n*****'),
]


@pytest.mark.parametrize("args, expected", Q36_CASES)
def test_q36_while_triangle(args, expected):
    verify(mod.while_triangle, args, expected, output=True)

Q37_CASES = [
    ((5, 0, -1), [5, 4, 3, 2, 1]),
    ((10, 0, -3), [10, 7, 4, 1]),
    ((0, 0, -1), []),
    ((1, 5, -1), []),
    ((3, -4, -2), [3, 1, -1, -3]),
]


@pytest.mark.parametrize("args, expected", Q37_CASES)
def test_q37_countdown(args, expected):
    verify(mod.countdown, args, expected)
