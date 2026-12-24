"""Tests for section 5: Conditional Statements."""
import pytest

from helpers import load, verify

mod = load("s05_conditional_statements")

Q1_CASES = [
    ((-1000000000,), False),
    ((-1,), False),
    ((0,), False),
    ((0.5,), True),
    ((1,), True),
    ((1000000000,), True),
]


@pytest.mark.parametrize("args, expected", Q1_CASES)
def test_q01_is_positive(args, expected):
    verify(mod.is_positive, args, expected)

Q2_CASES = [
    ((-7,), False),
    ((-2,), True),
    ((-1,), False),
    ((0,), True),
    ((1,), False),
    ((2,), True),
    ((1000000000000,), True),
    ((1000000000001,), False),
]


@pytest.mark.parametrize("args, expected", Q2_CASES)
def test_q02_is_even(args, expected):
    verify(mod.is_even, args, expected)

Q3_CASES = [
    ((0,), False),
    ((1,), False),
    ((17,), False),
    ((18,), True),
    ((19,), True),
    ((120,), True),
]


@pytest.mark.parametrize("args, expected", Q3_CASES)
def test_q03_can_vote(args, expected):
    verify(mod.can_vote, args, expected)

Q4_CASES = [
    ((0,), None),
    ((34,), None),
    ((34.5,), None),
    ((35,), 'Pass'),
    ((36,), 'Pass'),
    ((100,), 'Pass'),
]


@pytest.mark.parametrize("args, expected", Q4_CASES)
def test_q04_has_passed(args, expected):
    verify(mod.has_passed, args, expected)

Q5_CASES = [
    ((-10,), True),
    ((-3,), False),
    ((0,), True),
    ((4,), False),
    ((5,), True),
    ((6,), False),
    ((1000005,), True),
]


@pytest.mark.parametrize("args, expected", Q5_CASES)
def test_q05_is_divisible_by_5(args, expected):
    verify(mod.is_divisible_by_5, args, expected)

Q6_CASES = [
    (('',), False),
    (('1',), False),
    ((' ',), False),
    (('a',), True),
    (('b',), False),
    (('E',), True),
    (('u',), True),
    (('Z',), False),
]


@pytest.mark.parametrize("args, expected", Q6_CASES)
def test_q06_is_vowel(args, expected):
    verify(mod.is_vowel, args, expected)

Q7_CASES = [
    ((-1000000,), 1000000),
    ((-9,), 9),
    ((-0.5,), 0.5),
    ((0,), 0),
    ((0.5,), 0.5),
    ((9,), 9),
]


@pytest.mark.parametrize("args, expected", Q7_CASES)
def test_q07_absolute(args, expected):
    verify(mod.absolute, args, expected)

Q8_CASES = [
    ((1,), False),
    ((4,), True),
    ((100,), False),
    ((400,), True),
    ((1900,), False),
    ((2000,), True),
    ((2023,), False),
    ((2024,), True),
]


@pytest.mark.parametrize("args, expected", Q8_CASES)
def test_q08_is_leap_year(args, expected):
    verify(mod.is_leap_year, args, expected)

Q9_CASES = [
    (('',), True),
    ((' ',), False),
    (('a',), False),
    (('0',), False),
    (('hello',), False),
]


@pytest.mark.parametrize("args, expected", Q9_CASES)
def test_q09_is_empty(args, expected):
    verify(mod.is_empty, args, expected)

Q10_CASES = [
    ((-5,), None),
    ((0,), None),
    ((29,), None),
    ((30,), None),
    ((30.1,), 'Hot day'),
    ((31,), 'Hot day'),
    ((50,), 'Hot day'),
]


@pytest.mark.parametrize("args, expected", Q10_CASES)
def test_q10_is_hot(args, expected):
    verify(mod.is_hot, args, expected)

Q11_CASES = [
    ((-101,), False),
    ((0,), False),
    ((99,), False),
    ((100,), False),
    ((100.01,), True),
    ((101,), True),
]


@pytest.mark.parametrize("args, expected", Q11_CASES)
def test_q11_greater_than_100(args, expected):
    verify(mod.greater_than_100, args, expected)

Q12_CASES = [
    ((1, 1, 2, 3), True),
    ((2, 1, 2, 3), True),
    ((3, 1, 2, 3), True),
    ((4, 1, 2, 3), False),
    ((0, 0, 0, 0), True),
    ((-1, 1, 2, 3), False),
]


@pytest.mark.parametrize("args, expected", Q12_CASES)
def test_q12_in_three(args, expected):
    verify(mod.in_three, args, expected)

Q13_CASES = [
    ((-21,), True),
    ((0,), True),
    ((3,), False),
    ((7,), False),
    ((20,), False),
    ((21,), True),
    ((42,), True),
]


@pytest.mark.parametrize("args, expected", Q13_CASES)
def test_q13_multiple_of_3_and_7(args, expected):
    verify(mod.multiple_of_3_and_7, args, expected)

Q14_CASES = [
    ((0,), 0),
    ((999,), 999),
    ((1000,), 1000),
    ((1001,), 900.9),
    ((1200,), 1080.0),
    ((100000,), 90000.0),
]


@pytest.mark.parametrize("args, expected", Q14_CASES)
def test_q14_discounted(args, expected):
    verify(mod.discounted, args, expected)

Q15_CASES = [
    ((0,), None),
    ((125,), None),
    ((1253,), None),
    ((1254,), 'Access granted'),
    ((1255,), None),
    ((12540,), None),
]


@pytest.mark.parametrize("args, expected", Q15_CASES)
def test_q15_check_pin(args, expected):
    verify(mod.check_pin, args, expected)

Q16_CASES = [
    ((-1, 1), False),
    ((0, 0), True),
    ((5, 5), True),
    ((5, 6), False),
    ((2.0, 2), True),
    ((1000000000000, 1000000000000), True),
]


@pytest.mark.parametrize("args, expected", Q16_CASES)
def test_q16_are_equal(args, expected):
    verify(mod.are_equal, args, expected)

Q17_CASES = [
    (('',), False),
    (('1',), False),
    (('A',), True),
    (('B',), False),
    (('a',), True),
    (('aa',), False),
    (('z',), False),
]


@pytest.mark.parametrize("args, expected", Q17_CASES)
def test_q17_is_letter_a(args, expected):
    verify(mod.is_letter_a, args, expected)

Q18_CASES = [
    (('',), None),
    (('monday',), None),
    (('friday',), None),
    (('saturday',), 'Weekend'),
    (('Saturday',), 'Weekend'),
    (('sunday',), 'Weekend'),
    (('SUNDAY',), 'Weekend'),
    (('sun',), None),
]


@pytest.mark.parametrize("args, expected", Q18_CASES)
def test_q18_weekend(args, expected):
    verify(mod.weekend, args, expected)

Q19_CASES = [
    ((-100,), 10000),
    ((-3,), 9),
    ((-0.5,), 0.25),
    ((0,), None),
    ((1,), None),
    ((10,), None),
]


@pytest.mark.parametrize("args, expected", Q19_CASES)
def test_q19_square_if_negative(args, expected):
    verify(mod.square_if_negative, args, expected)

Q20_CASES = [
    (('',), None),
    (('Admin',), None),
    (('admi',), None),
    (('admin',), 'Welcome admin'),
    (('admin1',), None),
    (('user',), None),
]


@pytest.mark.parametrize("args, expected", Q20_CASES)
def test_q20_welcome(args, expected):
    verify(mod.welcome, args, expected)

Q21_CASES = [
    ((-15,), True),
    ((0,), True),
    ((3,), False),
    ((5,), False),
    ((14,), False),
    ((15,), True),
    ((30,), True),
]


@pytest.mark.parametrize("args, expected", Q21_CASES)
def test_q21_multiple_of_3_and_5(args, expected):
    verify(mod.multiple_of_3_and_5, args, expected)

Q22_CASES = [
    ((-1000000000,), True),
    ((-1,), True),
    ((-0.001,), True),
    ((0,), False),
    ((0.001,), False),
    ((1,), False),
]


@pytest.mark.parametrize("args, expected", Q22_CASES)
def test_q22_is_negative(args, expected):
    verify(mod.is_negative, args, expected)

Q23_CASES = [
    (('', 'a'), False),
    (('abc', 'a'), True),
    (('abc', 'c'), True),
    (('abc', 'A'), False),
    (('abc', 'd'), False),
    (('a b', ' '), True),
]


@pytest.mark.parametrize("args, expected", Q23_CASES)
def test_q23_has_char(args, expected):
    verify(mod.has_char, args, expected)

Q24_CASES = [
    (([], 1), False),
    (([1], 1), True),
    (([1, 2, 3], 3), True),
    (((1, 2, 3), 2), True),
    (((1, 2), 5), False),
    ((['a'], 'A'), False),
]


@pytest.mark.parametrize("args, expected", Q24_CASES)
def test_q24_has_value(args, expected):
    verify(mod.has_value, args, expected)

Q25_CASES = [
    (({}, 'a'), False),
    (({'a': 1}, 'a'), True),
    (({'a': 1}, 'b'), False),
    (({'a': 1}, 1), False),
    (({0: None}, 0), True),
]


@pytest.mark.parametrize("args, expected", Q25_CASES)
def test_q25_has_key(args, expected):
    verify(mod.has_key, args, expected)

Q26_CASES = [
    (({}, 1), False),
    (({'a': 1}, 1), True),
    (({'a': 1}, 2), False),
    (({'a': 1}, 'a'), False),
    (({'a': 0, 'b': 0}, 0), True),
]


@pytest.mark.parametrize("args, expected", Q26_CASES)
def test_q26_has_dict_value(args, expected):
    verify(mod.has_dict_value, args, expected)

Q27_CASES = [
    ((-3,), 'Odd'),
    ((-2,), 'Even'),
    ((0,), 'Even'),
    ((1,), 'Odd'),
    ((2,), 'Even'),
    ((999999999,), 'Odd'),
    ((1000000000000,), 'Even'),
]


@pytest.mark.parametrize("args, expected", Q27_CASES)
def test_q27_even_or_odd(args, expected):
    verify(mod.even_or_odd, args, expected)

Q28_CASES = [
    ((-1000000000,), 'Negative'),
    ((-1,), 'Negative'),
    ((-0.5,), 'Negative'),
    ((0,), 'Positive'),
    ((0.5,), 'Positive'),
    ((1,), 'Positive'),
]


@pytest.mark.parametrize("args, expected", Q28_CASES)
def test_q28_sign(args, expected):
    verify(mod.sign, args, expected)

Q29_CASES = [
    ((-5, -9), -5),
    ((-1, 1), 1),
    ((0, 0), 0),
    ((7, 9), 9),
    ((9, 7), 9),
    ((1000000000, 1000000001), 1000000001),
]


@pytest.mark.parametrize("args, expected", Q29_CASES)
def test_q29_larger(args, expected):
    verify(mod.larger, args, expected)

Q30_CASES = [
    ((-11,), 'Invalid'),
    ((-1,), 'Invalid'),
    ((0,), 'Not eligible'),
    ((17,), 'Not eligible'),
    ((18,), 'Eligible'),
    ((100,), 'Eligible'),
]


@pytest.mark.parametrize("args, expected", Q30_CASES)
def test_q30_voting_status(args, expected):
    verify(mod.voting_status, args, expected)

Q31_CASES = [
    ((0,), 'Fail'),
    ((34,), 'Fail'),
    ((34.9,), 'Fail'),
    ((35,), 'Pass'),
    ((36,), 'Pass'),
    ((100,), 'Pass'),
]


@pytest.mark.parametrize("args, expected", Q31_CASES)
def test_q31_result(args, expected):
    verify(mod.result, args, expected)

Q32_CASES = [
    ((1,), False),
    ((4,), True),
    ((100,), False),
    ((400,), True),
    ((1900,), False),
    ((2000,), True),
    ((2023,), False),
    ((2024,), True),
    ((2100,), False),
]


@pytest.mark.parametrize("args, expected", Q32_CASES)
def test_q32_is_leap(args, expected):
    verify(mod.is_leap, args, expected)

Q33_CASES = [
    (('A',), 'Vowel'),
    (('B',), 'Consonant'),
    (('a',), 'Vowel'),
    (('b',), 'Consonant'),
    (('E',), 'Vowel'),
    (('y',), 'Consonant'),
    (('z',), 'Consonant'),
    (('U',), 'Vowel'),
]


@pytest.mark.parametrize("args, expected", Q33_CASES)
def test_q33_vowel_or_consonant(args, expected):
    verify(mod.vowel_or_consonant, args, expected)

Q34_CASES = [
    ((-9,), True),
    ((-1,), False),
    ((0,), True),
    ((1,), False),
    ((3,), True),
    ((67,), False),
    ((999999,), True),
]


@pytest.mark.parametrize("args, expected", Q34_CASES)
def test_q34_is_divisible_by_3(args, expected):
    verify(mod.is_divisible_by_3, args, expected)

Q35_CASES = [
    ((-121,), True),
    ((0,), False),
    ((11,), False),
    ((99,), False),
    ((100,), False),
    ((101,), True),
    ((123,), False),
    ((999,), True),
    ((1001,), False),
]


@pytest.mark.parametrize("args, expected", Q35_CASES)
def test_q35_is_three_digit_palindrome(args, expected):
    verify(mod.is_three_digit_palindrome, args, expected)

Q36_CASES = [
    (('A',), 'uppercase'),
    (('M',), 'uppercase'),
    (('Z',), 'uppercase'),
    (('a',), 'lowercase'),
    (('m',), 'lowercase'),
    (('z',), 'lowercase'),
]


@pytest.mark.parametrize("args, expected", Q36_CASES)
def test_q36_letter_case(args, expected):
    verify(mod.letter_case, args, expected)

Q37_CASES = [
    (('', 0), 'Invalid credentials'),
    (('abc', 123), 'Login successful'),
    (('abc', 1234), 'Invalid credentials'),
    (('ABC', 123), 'Invalid credentials'),
    (('abcd', 123), 'Invalid credentials'),
    (('abc', '123'), 'Invalid credentials'),
]


@pytest.mark.parametrize("args, expected", Q37_CASES)
def test_q37_login(args, expected):
    verify(mod.login, args, expected)

Q38_CASES = [
    ((-1000,), False),
    ((-999,), True),
    ((-100,), True),
    ((-99,), False),
    ((0,), False),
    ((99,), False),
    ((100,), True),
    ((999,), True),
    ((1000,), False),
]


@pytest.mark.parametrize("args, expected", Q38_CASES)
def test_q38_is_three_digit(args, expected):
    verify(mod.is_three_digit, args, expected)

Q39_CASES = [
    ((-100,), False),
    ((-45,), True),
    ((-10,), True),
    ((-9,), False),
    ((0,), False),
    ((7,), False),
    ((10,), True),
    ((99,), True),
    ((100,), False),
]


@pytest.mark.parametrize("args, expected", Q39_CASES)
def test_q39_is_two_digit(args, expected):
    verify(mod.is_two_digit, args, expected)

Q40_CASES = [
    ((0, 0), ('No profit no loss', 0)),
    ((100, 90), ('Loss', 10)),
    ((100, 100), ('No profit no loss', 0)),
    ((100, 101), ('Profit', 1)),
    ((90, 100), ('Profit', 10)),
    ((1000000, 1), ('Loss', 999999)),
]


@pytest.mark.parametrize("args, expected", Q40_CASES)
def test_q40_profit_or_loss(args, expected):
    verify(mod.profit_or_loss, args, expected)

Q41_CASES = [
    ((' ',), False),
    (('/',), False),
    (('0',), True),
    (('5',), True),
    (('9',), True),
    ((':',), False),
    (('a',), False),
]


@pytest.mark.parametrize("args, expected", Q41_CASES)
def test_q41_is_digit_char(args, expected):
    verify(mod.is_digit_char, args, expected)

Q42_CASES = [
    ((-10, 100, 90), False),
    ((0, 90, 90), False),
    ((1, 1, 178), True),
    ((60, 60, 60), True),
    ((90, 45, 45), True),
    ((90, 90, 90), False),
    ((50, 60, 60), False),
]


@pytest.mark.parametrize("args, expected", Q42_CASES)
def test_q42_valid_angles(args, expected):
    verify(mod.valid_angles, args, expected)

Q43_CASES = [
    ((1,), False),
    ((99,), False),
    ((100,), True),
    ((101,), False),
    ((1900,), True),
    ((2000,), True),
    ((2110,), False),
]


@pytest.mark.parametrize("args, expected", Q43_CASES)
def test_q43_is_century(args, expected):
    verify(mod.is_century, args, expected)

Q44_CASES = [
    ((-20,), True),
    ((-5,), False),
    ((0,), True),
    ((9,), False),
    ((10,), True),
    ((11,), False),
    ((1000,), True),
]


@pytest.mark.parametrize("args, expected", Q44_CASES)
def test_q44_multiple_of_10(args, expected):
    verify(mod.multiple_of_10, args, expected)

Q45_CASES = [
    ((0,), 0),
    ((1,), 5),
    ((99,), 495),
    ((100,), 500),
    ((101,), 707),
    ((110,), 770),
    ((1000,), 7000),
]


@pytest.mark.parametrize("args, expected", Q45_CASES)
def test_q45_bill(args, expected):
    verify(mod.bill, args, expected)

Q46_CASES = [
    ((-1,), False),
    ((0,), False),
    ((1,), True),
    ((25,), True),
    ((50,), True),
    ((51,), False),
]


@pytest.mark.parametrize("args, expected", Q46_CASES)
def test_q46_in_range_1_50(args, expected):
    verify(mod.in_range_1_50, args, expected)

Q47_CASES = [
    (('',), False),
    (('Python',), False),
    (('pytho',), False),
    (('python',), True),
    (('python ',), False),
]


@pytest.mark.parametrize("args, expected", Q47_CASES)
def test_q47_is_python(args, expected):
    verify(mod.is_python, args, expected)

Q48_CASES = [
    (('',), False),
    (('A',), True),
    (('Apple',), True),
    (('apple',), False),
    (('BA',), False),
]


@pytest.mark.parametrize("args, expected", Q48_CASES)
def test_q48_starts_with_A(args, expected):
    verify(mod.starts_with_A, args, expected)

Q49_CASES = [
    (('',), False),
    (('@',), True),
    (('abc@',), True),
    (('@abc',), False),
    (('abc',), False),
]


@pytest.mark.parametrize("args, expected", Q49_CASES)
def test_q49_ends_with_at(args, expected):
    verify(mod.ends_with_at, args, expected)

Q50_CASES = [
    (('', ''), True),
    (('a', 'a'), True),
    (('a', 'A'), False),
    (('ab', 'abc'), False),
    (('hi ', 'hi'), False),
]


@pytest.mark.parametrize("args, expected", Q50_CASES)
def test_q50_same_text(args, expected):
    verify(mod.same_text, args, expected)

Q51_CASES = [
    (([],), False),
    (([30],), True),
    (([1, 2, 3],), False),
    (([10, 20, 30],), True),
    (([3, 0],), False),
    (([30, 30],), True),
]


@pytest.mark.parametrize("args, expected", Q51_CASES)
def test_q51_has_30(args, expected):
    verify(mod.has_30, args, expected)

Q52_CASES = [
    (([],), False),
    (([-30],), False),
    (([25, 100],), False),
    (([26],), True),
    (([100, 1],), True),
]


@pytest.mark.parametrize("args, expected", Q52_CASES)
def test_q52_first_above_25(args, expected):
    verify(mod.first_above_25, args, expected)

Q53_CASES = [
    (([],), False),
    (([50],), True),
    (([50, 1],), False),
    (([1, 50],), True),
    (([49],), False),
]


@pytest.mark.parametrize("args, expected", Q53_CASES)
def test_q53_last_is_50(args, expected):
    verify(mod.last_is_50, args, expected)

Q54_CASES = [
    (([],), False),
    ((['Priya'],), True),
    ((['priya'],), False),
    ((['Amit', 'Priya'],), True),
    ((['Priyanka'],), False),
]


@pytest.mark.parametrize("args, expected", Q54_CASES)
def test_q54_has_priya(args, expected):
    verify(mod.has_priya, args, expected)

Q55_CASES = [
    (([],), False),
    (([1, 2],), False),
    (([1, 2, 3],), True),
    (([1, 2, 3, 4],), False),
    (([[1, 2, 3]],), False),
]


@pytest.mark.parametrize("args, expected", Q55_CASES)
def test_q55_has_three(args, expected):
    verify(mod.has_three, args, expected)

Q56_CASES = [
    (([],), False),
    ((['python'],), False),
    (([1, 'python'],), True),
    ((['python', 1],), False),
    (([1, 'Python', 2],), False),
]


@pytest.mark.parametrize("args, expected", Q56_CASES)
def test_q56_second_is_python(args, expected):
    verify(mod.second_is_python, args, expected)

Q57_CASES = [
    (({},), False),
    (({'name': 'A'},), True),
    (({'Name': 'A'},), False),
    (({'age': 2},), False),
    (({'name': ''},), True),
]


@pytest.mark.parametrize("args, expected", Q57_CASES)
def test_q57_has_name_key(args, expected):
    verify(mod.has_name_key, args, expected)

Q58_CASES = [
    (({'marks': 0},), False),
    (({'marks': 39},), False),
    (({'marks': 40},), True),
    (({'marks': 41},), True),
    (({'marks': 100},), True),
]


@pytest.mark.parametrize("args, expected", Q58_CASES)
def test_q58_marks_ok(args, expected):
    verify(mod.marks_ok, args, expected)

Q59_CASES = [
    (({'price': 0},), True),
    (({'price': 999},), True),
    (({'price': 999.99},), True),
    (({'price': 1000},), False),
    (({'price': 5000},), False),
]


@pytest.mark.parametrize("args, expected", Q59_CASES)
def test_q59_is_affordable(args, expected):
    verify(mod.is_affordable, args, expected)

Q60_CASES = [
    (({'department': ''},), False),
    (({'department': 'Java'},), False),
    (({'department': 'python'},), False),
    (({'department': 'Python'},), True),
]


@pytest.mark.parametrize("args, expected", Q60_CASES)
def test_q60_in_python_dept(args, expected):
    verify(mod.in_python_dept, args, expected)

Q61_CASES = [
    (({'username': 'a', 'role': 'b'},), False),
    (({'username': 'admin', 'role': 'student'},), False),
    (({'username': 'raj', 'role': 'trainer'},), False),
    (({'username': 'admin', 'role': 'trainer'},), True),
]


@pytest.mark.parametrize("args, expected", Q61_CASES)
def test_q61_is_admin_trainer(args, expected):
    verify(mod.is_admin_trainer, args, expected)

Q62_CASES = [
    ((-1,), 'Invalid'),
    ((0,), 'F'),
    ((34,), 'F'),
    ((35,), 'D'),
    ((59.9,), 'D'),
    ((60,), 'C'),
    ((74.5,), 'C'),
    ((75,), 'B'),
    ((89.5,), 'B'),
    ((90,), 'A'),
    ((100,), 'A'),
    ((105,), 'Invalid'),
]


@pytest.mark.parametrize("args, expected", Q62_CASES)
def test_q62_grade(args, expected):
    verify(mod.grade, args, expected)

Q63_CASES = [
    ((-1000000000,), 'Negative'),
    ((-1,), 'Negative'),
    ((0,), 'Zero'),
    ((1,), 'Positive'),
    ((1000000000,), 'Positive'),
]


@pytest.mark.parametrize("args, expected", Q63_CASES)
def test_q63_number_type(args, expected):
    verify(mod.number_type, args, expected)

Q64_CASES = [
    ((-3, -2, -1), -1),
    ((0, 0, 0), 0),
    ((1, 2, 3), 3),
    ((3, 2, 1), 3),
    ((2, 3, 1), 3),
    ((5, 5, 2), 5),
    ((2, 5, 5), 5),
    ((5, 2, 5), 5),
]


@pytest.mark.parametrize("args, expected", Q64_CASES)
def test_q64_largest_of_three(args, expected):
    verify(mod.largest_of_three, args, expected)

Q65_CASES = [
    ((-1,), 'Invalid'),
    ((0,), 'Invalid'),
    ((1,), 'Sunday'),
    ((2,), 'Monday'),
    ((3,), 'Tuesday'),
    ((4,), 'Wednesday'),
    ((5,), 'Thursday'),
    ((6,), 'Friday'),
    ((7,), 'Saturday'),
    ((8,), 'Invalid'),
]


@pytest.mark.parametrize("args, expected", Q65_CASES)
def test_q65_day_name(args, expected):
    verify(mod.day_name, args, expected)

Q66_CASES = [
    ((5, 0, '+'), 5),
    ((5, 3, '-'), 2),
    ((-4, 3, '*'), -12),
    ((7, 2, '/'), 3.5),
    ((0, 5, '/'), 0.0),
    ((5, 0, '/'), 'Cannot divide by zero'),
    ((1, 2, '%'), 'Invalid choice'),
]


@pytest.mark.parametrize("args, expected", Q66_CASES)
def test_q66_calculate(args, expected):
    verify(mod.calculate, args, expected)

Q67_CASES = [
    ((' ',), 'special'),
    (('0',), 'digit'),
    (('9',), 'digit'),
    (('@',), 'special'),
    (('A',), 'uppercase'),
    (('Z',), 'uppercase'),
    (('_',), 'special'),
    (('a',), 'lowercase'),
    (('z',), 'lowercase'),
    (('{',), 'special'),
]


@pytest.mark.parametrize("args, expected", Q67_CASES)
def test_q67_char_type(args, expected):
    verify(mod.char_type, args, expected)

Q68_CASES = [
    ((1, 1, 1), 'Equilateral'),
    ((2, 2, 3), 'Isosceles'),
    ((3, 2, 2), 'Isosceles'),
    ((2, 3, 2), 'Isosceles'),
    ((3, 4, 5), 'Scalene'),
    ((111, 111, 111), 'Equilateral'),
]


@pytest.mark.parametrize("args, expected", Q68_CASES)
def test_q68_triangle_type(args, expected):
    verify(mod.triangle_type, args, expected)

Q69_CASES = [
    ((10, 1), 'underweight'),
    ((18.4, 1), 'underweight'),
    ((18.5, 1), 'normal'),
    ((70, 1.72), 'normal'),
    ((24.95, 1), 'normal'),
    ((25, 1), 'overweight'),
    ((29.9, 1), 'overweight'),
    ((30, 1), 'obese'),
]


@pytest.mark.parametrize("args, expected", Q69_CASES)
def test_q69_bmi_category(args, expected):
    verify(mod.bmi_category, args, expected)

Q70_CASES = [
    ((-1,), 'invalid'),
    ((0,), 'child'),
    ((12,), 'child'),
    ((13,), 'teenager'),
    ((19,), 'teenager'),
    ((20,), 'adult'),
    ((59,), 'adult'),
    ((60,), 'senior citizen'),
    ((120,), 'senior citizen'),
    ((121,), 'invalid'),
]


@pytest.mark.parametrize("args, expected", Q70_CASES)
def test_q70_age_group(args, expected):
    verify(mod.age_group, args, expected)

Q71_CASES = [
    ((0,), None),
    ((1,), 31),
    ((2,), 28),
    ((3,), 31),
    ((4,), 30),
    ((5,), 31),
    ((6,), 30),
    ((7,), 31),
    ((8,), 31),
    ((9,), 30),
    ((10,), 31),
    ((11,), 30),
    ((12,), 31),
    ((13,), None),
]


@pytest.mark.parametrize("args, expected", Q71_CASES)
def test_q71_days_in_month(args, expected):
    verify(mod.days_in_month, args, expected)

Q72_CASES = [
    ((0,), 0),
    ((1,), 3),
    ((99,), 297),
    ((100,), 300),
    ((101,), 305),
    ((200,), 800),
    ((201,), 808),
    ((250,), 1200),
    ((1000,), 7200),
]


@pytest.mark.parametrize("args, expected", Q72_CASES)
def test_q72_slab_bill(args, expected):
    verify(mod.slab_bill, args, expected)

Q73_CASES = [
    ((0,), 0),
    ((250000,), 0),
    ((250001,), 0.05),
    ((500000,), 12500.0),
    ((500001,), 12500.1),
    ((600000,), 22500.0),
    ((1000000,), 62500.0),
    ((1000001,), 62500.2),
    ((2000000,), 262500.0),
]


@pytest.mark.parametrize("args, expected", Q73_CASES)
def test_q73_income_tax(args, expected):
    verify(mod.income_tax, args, expected)

Q74_CASES = [
    ((-10,), 'freezing'),
    ((0,), 'freezing'),
    ((0.5,), 'cold'),
    ((15,), 'cold'),
    ((16,), 'warm'),
    ((30,), 'warm'),
    ((31,), 'hot'),
    ((50,), 'hot'),
]


@pytest.mark.parametrize("args, expected", Q74_CASES)
def test_q74_describe_temp(args, expected):
    verify(mod.describe_temp, args, expected)

Q75_CASES = [
    (('',), 'invalid'),
    (('blue',), 'invalid'),
    (('green',), 'go'),
    (('red',), 'stop'),
    (('yellow',), 'wait'),
    (('Red',), 'invalid'),
]


@pytest.mark.parametrize("args, expected", Q75_CASES)
def test_q75_traffic(args, expected):
    verify(mod.traffic, args, expected)

Q76_CASES = [
    ((0, 0), 'origin'),
    ((5, 0), 'x-axis'),
    ((-5, 0), 'x-axis'),
    ((0, 5), 'y-axis'),
    ((0, -5), 'y-axis'),
    ((1, 1), 'Q1'),
    ((-1, 1), 'Q2'),
    ((-1, -1), 'Q3'),
    ((1, -1), 'Q4'),
]


@pytest.mark.parametrize("args, expected", Q76_CASES)
def test_q76_quadrant(args, expected):
    verify(mod.quadrant, args, expected)

Q77_CASES = [
    ((0,), 'invalid'),
    ((1,), 'winter'),
    ((2,), 'winter'),
    ((3,), 'summer'),
    ((4,), 'summer'),
    ((5,), 'summer'),
    ((6,), 'rainy'),
    ((7,), 'rainy'),
    ((8,), 'rainy'),
    ((9,), 'rainy'),
    ((10,), 'autumn'),
    ((11,), 'autumn'),
    ((12,), 'winter'),
    ((13,), 'invalid'),
]


@pytest.mark.parametrize("args, expected", Q77_CASES)
def test_q77_season(args, expected):
    verify(mod.season, args, expected)

Q78_CASES = [
    ((0,), 'within limit'),
    ((59,), 'within limit'),
    ((60,), 'within limit'),
    ((61,), 'warning'),
    ((80,), 'warning'),
    ((81,), 'fine'),
    ((100,), 'fine'),
    ((101,), 'licence suspended'),
    ((200,), 'licence suspended'),
]


@pytest.mark.parametrize("args, expected", Q78_CASES)
def test_q78_speed_check(args, expected):
    verify(mod.speed_check, args, expected)

Q79_CASES = [
    ((-1,), 'invalid'),
    ((0,), 'fail'),
    ((34,), 'fail'),
    ((35,), 'third class'),
    ((49,), 'third class'),
    ((50,), 'second class'),
    ((59,), 'second class'),
    ((60,), 'first class'),
    ((74,), 'first class'),
    ((75,), 'distinction'),
    ((100,), 'distinction'),
    ((101,), 'invalid'),
]


@pytest.mark.parametrize("args, expected", Q79_CASES)
def test_q79_division(args, expected):
    verify(mod.division, args, expected)

Q80_CASES = [
    ((1,), 1),
    ((9,), 1),
    ((10,), 2),
    ((99,), 2),
    ((100,), 3),
    ((999,), 3),
    ((1000,), 'more than 3'),
    ((123456,), 'more than 3'),
]


@pytest.mark.parametrize("args, expected", Q80_CASES)
def test_q80_count_digits(args, expected):
    verify(mod.count_digits, args, expected)

Q81_CASES = [
    (('circle', 0), 0.0),
    (('circle', 1), 3.14),
    (('circle', 10), 314.0),
    (('rectangle', 4, 5), 20),
    (('triangle', 3, 5), 7.5),
    (('square', 2), None),
]


@pytest.mark.parametrize("args, expected", Q81_CASES)
def test_q81_area(args, expected):
    verify(mod.area, args, expected)

Q82_CASES = [
    (({'marks': 0},), 'fail'),
    (({'marks': 34},), 'fail'),
    (({'marks': 35},), 'pass'),
    (({'marks': 59},), 'pass'),
    (({'marks': 60},), 'first class'),
    (({'marks': 74},), 'first class'),
    (({'marks': 75},), 'distinction'),
    (({'marks': 100},), 'distinction'),
]


@pytest.mark.parametrize("args, expected", Q82_CASES)
def test_q82_student_result(args, expected):
    verify(mod.student_result, args, expected)

Q83_CASES = [
    ((-3, -2, -1), -1),
    ((0, 0, 0), 0),
    ((3, 2, 1), 3),
    ((1, 3, 2), 3),
    ((5, 5, 2), 5),
    ((2, 5, 5), 5),
    ((5, 2, 5), 5),
]


@pytest.mark.parametrize("args, expected", Q83_CASES)
def test_q83_nested_largest(args, expected):
    verify(mod.nested_largest, args, expected)

Q84_CASES = [
    ((-3, -2, -1), -3),
    ((0, 0, 0), 0),
    ((3, 2, 1), 1),
    ((1, 3, 2), 1),
    ((2, 2, 5), 2),
    ((5, 2, 2), 2),
    ((2, 5, 2), 2),
]


@pytest.mark.parametrize("args, expected", Q84_CASES)
def test_q84_nested_smallest(args, expected):
    verify(mod.nested_smallest, args, expected)

Q85_CASES = [
    ((-4,), 'Not positive'),
    ((-1,), 'Not positive'),
    ((0,), 'Not positive'),
    ((1,), 'Odd'),
    ((2,), 'Even'),
    ((101,), 'Odd'),
]


@pytest.mark.parametrize("args, expected", Q85_CASES)
def test_q85_positive_parity(args, expected):
    verify(mod.positive_parity, args, expected)

Q86_CASES = [
    ((1,), False),
    ((4,), True),
    ((100,), False),
    ((200,), False),
    ((400,), True),
    ((1900,), False),
    ((2000,), True),
    ((2024,), True),
]


@pytest.mark.parametrize("args, expected", Q86_CASES)
def test_q86_nested_leap(args, expected):
    verify(mod.nested_leap, args, expected)

Q87_CASES = [
    (('', 0), 'Wrong username'),
    (('x', 123), 'Wrong username'),
    (('x', 1), 'Wrong username'),
    (('abc', 1), 'Wrong password'),
    (('abc', 123), 'Login successful'),
]


@pytest.mark.parametrize("args, expected", Q87_CASES)
def test_q87_nested_login(args, expected):
    verify(mod.nested_login, args, expected)

Q88_CASES = [
    ((0, True), 'Underage'),
    ((17, False), 'Underage'),
    ((17, True), 'Underage'),
    ((18, False), 'Not a citizen'),
    ((18, True), 'Eligible'),
    ((90, True), 'Eligible'),
]


@pytest.mark.parametrize("args, expected", Q88_CASES)
def test_q88_voting_check(args, expected):
    verify(mod.voting_check, args, expected)

Q89_CASES = [
    ((0, 0, 0), 'Not admitted'),
    ((59, 100, 100), 'Not admitted'),
    ((60, 49, 50), 'Not admitted'),
    ((60, 50, 49), 'Not admitted'),
    ((60, 50, 50), 'Admitted'),
    ((100, 100, 100), 'Admitted'),
]


@pytest.mark.parametrize("args, expected", Q89_CASES)
def test_q89_admission(args, expected):
    verify(mod.admission, args, expected)

Q90_CASES = [
    ((1111, 500, 100), 'Invalid PIN'),
    ((1234, 0, 100), 'Insufficient balance'),
    ((1234, 500, 0), 'Invalid amount'),
    ((1234, 500, -100), 'Invalid amount'),
    ((1234, 500, 150), 'Invalid amount'),
    ((1234, 500, 100), 'Success'),
    ((1234, 500, 500), 'Success'),
    ((1234, 500, 600), 'Insufficient balance'),
]


@pytest.mark.parametrize("args, expected", Q90_CASES)
def test_q90_atm(args, expected):
    verify(mod.atm, args, expected)

Q91_CASES = [
    ((-15,), 'Not positive'),
    ((0,), 'Not positive'),
    ((1,), 'Neither'),
    ((3,), 'Only 3'),
    ((5,), 'Only 5'),
    ((15,), 'Both'),
    ((16,), 'Neither'),
    ((30,), 'Both'),
]


@pytest.mark.parametrize("args, expected", Q91_CASES)
def test_q91_divisibility(args, expected):
    verify(mod.divisibility, args, expected)

Q92_CASES = [
    ((0,), 'Fail'),
    ((34,), 'Fail'),
    ((35,), 'Pass'),
    ((74,), 'Pass'),
    ((75,), 'Distinction'),
    ((100,), 'Distinction'),
]


@pytest.mark.parametrize("args, expected", Q92_CASES)
def test_q92_distinction_check(args, expected):
    verify(mod.distinction_check, args, expected)

Q93_CASES = [
    ((' ',), 'Not an alphabet'),
    (('1',), 'Not an alphabet'),
    (('@',), 'Not an alphabet'),
    (('A',), 'Vowel'),
    (('b',), 'Consonant'),
    (('e',), 'Vowel'),
    (('Z',), 'Consonant'),
]


@pytest.mark.parametrize("args, expected", Q93_CASES)
def test_q93_alpha_check(args, expected):
    verify(mod.alpha_check, args, expected)

Q94_CASES = [
    ((0, 2, 1), 'Not quadratic'),
    ((1, -3, 2), 'real and distinct'),
    ((1, 2, 1), 'real and equal'),
    ((1, 0, 1), 'imaginary'),
    ((1, 0, -1), 'real and distinct'),
    ((-1, 0, -1), 'imaginary'),
    ((2, 4, 2), 'real and equal'),
]


@pytest.mark.parametrize("args, expected", Q94_CASES)
def test_q94_roots(args, expected):
    verify(mod.roots, args, expected)

Q95_CASES = [
    ((0, 900), 'Low salary'),
    ((29999, 900), 'Low salary'),
    ((30000, 699), 'Low credit score'),
    ((30000, 700), 'Approved'),
    ((100000, 300), 'Low credit score'),
]


@pytest.mark.parametrize("args, expected", Q95_CASES)
def test_q95_loan(args, expected):
    verify(mod.loan, args, expected)

Q96_CASES = [
    ((False, 0), 0.0),
    ((False, 1000), 980.0),
    ((True, 1000), 950.0),
    ((True, 1999), 1899.05),
    ((True, 2000), 1800.0),
    ((True, 4999), 4499.1),
    ((True, 5000), 4000.0),
    ((False, 5000), 4900.0),
]


@pytest.mark.parametrize("args, expected", Q96_CASES)
def test_q96_final_amount(args, expected):
    verify(mod.final_amount, args, expected)

Q97_CASES = [
    ((0, 1, 1), 'Invalid'),
    ((-1, 2, 2), 'Invalid'),
    ((1, 2, 3), 'Invalid'),
    ((1, 2, 10), 'Invalid'),
    ((10, 2, 1), 'Invalid'),
    ((2, 2, 2), 'Equilateral'),
    ((2, 2, 3), 'Isosceles'),
    ((3, 4, 5), 'Scalene'),
]


@pytest.mark.parametrize("args, expected", Q97_CASES)
def test_q97_checked_triangle(args, expected):
    verify(mod.checked_triangle, args, expected)

Q98_CASES = [
    ((0, True), 'Underage'),
    ((17, True), 'Underage'),
    ((18, False), 'Test failed'),
    ((18, True), 'Licence granted'),
    ((60, True), 'Licence granted'),
]


@pytest.mark.parametrize("args, expected", Q98_CASES)
def test_q98_licence(args, expected):
    verify(mod.licence, args, expected)

Q99_CASES = [
    ((0, 100), 'Not allowed'),
    ((74.9, 100), 'Not allowed'),
    ((75, 34), 'Fail'),
    ((75, 35), 'Pass'),
    ((100, 0), 'Fail'),
    ((100, 100), 'Pass'),
]


@pytest.mark.parametrize("args, expected", Q99_CASES)
def test_q99_exam_result(args, expected):
    verify(mod.exam_result, args, expected)

Q100_CASES = [
    ((-2,), 'Out of range'),
    ((0,), 'Out of range'),
    ((1,), 'Odd'),
    ((2,), 'Even'),
    ((99,), 'Odd'),
    ((100,), 'Even'),
    ((101,), 'Out of range'),
]


@pytest.mark.parametrize("args, expected", Q100_CASES)
def test_q100_range_parity(args, expected):
    verify(mod.range_parity, args, expected)

Q101_CASES = [
    ((0, False), 100),
    ((11, True), 150),
    ((12, False), 200),
    ((12, True), 250),
    ((59, False), 200),
    ((60, False), 150),
    ((60, True), 200),
]


@pytest.mark.parametrize("args, expected", Q101_CASES)
def test_q101_ticket_price(args, expected):
    verify(mod.ticket_price, args, expected)

Q102_CASES = [
    ((False, 5, 25), 'No degree'),
    ((True, 0, 25), 'Not enough experience'),
    ((True, 1, 40), 'Not enough experience'),
    ((True, 2, 31), 'Over age limit'),
    ((True, 2, 30), 'Eligible'),
    ((True, 10, 22), 'Eligible'),
]


@pytest.mark.parametrize("args, expected", Q102_CASES)
def test_q102_job_eligible(args, expected):
    verify(mod.job_eligible, args, expected)
