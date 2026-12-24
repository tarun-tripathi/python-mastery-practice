"""Tests for section 13: Pattern Programming."""
import pytest

from helpers import load, verify

mod = load("s13_pattern_programming")

Q1_CASES = [
    ((1,), '*'),
    ((2,), '**\n**'),
    ((4,), '****\n****\n****\n****'),
    ((5,), '*****\n*****\n*****\n*****\n*****'),
]


@pytest.mark.parametrize("args, expected", Q1_CASES)
def test_q01_solid_square(args, expected):
    verify(mod.solid_square, args, expected, output=True)

Q2_CASES = [
    ((1,), '*'),
    ((2,), '**\n**'),
    ((4,), '****\n*  *\n*  *\n****'),
    ((5,), '*****\n*   *\n*   *\n*   *\n*****'),
]


@pytest.mark.parametrize("args, expected", Q2_CASES)
def test_q02_hollow_square(args, expected):
    verify(mod.hollow_square, args, expected, output=True)

Q3_CASES = [
    ((1,), '*'),
    ((2,), '*\n**'),
    ((4,), '*\n**\n***\n****'),
    ((5,), '*\n**\n***\n****\n*****'),
]


@pytest.mark.parametrize("args, expected", Q3_CASES)
def test_q03_left_triangle(args, expected):
    verify(mod.left_triangle, args, expected, output=True)

Q4_CASES = [
    ((1,), '*'),
    ((2,), '**\n*'),
    ((4,), '****\n***\n**\n*'),
    ((5,), '*****\n****\n***\n**\n*'),
]


@pytest.mark.parametrize("args, expected", Q4_CASES)
def test_q04_inverted_triangle(args, expected):
    verify(mod.inverted_triangle, args, expected, output=True)

Q5_CASES = [
    ((1,), '*'),
    ((2,), '*\n**'),
    ((4,), '*\n**\n* *\n****'),
    ((5,), '*\n**\n* *\n*  *\n*****'),
]


@pytest.mark.parametrize("args, expected", Q5_CASES)
def test_q05_hollow_triangle(args, expected):
    verify(mod.hollow_triangle, args, expected, output=True)

Q6_CASES = [
    ((1,), '*'),
    ((2,), ' *\n**'),
    ((4,), '   *\n  **\n ***\n****'),
    ((5,), '    *\n   **\n  ***\n ****\n*****'),
]


@pytest.mark.parametrize("args, expected", Q6_CASES)
def test_q06_right_aligned(args, expected):
    verify(mod.right_aligned, args, expected, output=True)

Q7_CASES = [
    ((1,), '*'),
    ((2,), ' *\n***'),
    ((4,), '   *\n  ***\n *****\n*******'),
    ((5,), '    *\n   ***\n  *****\n *******\n*********'),
]


@pytest.mark.parametrize("args, expected", Q7_CASES)
def test_q07_pyramid(args, expected):
    verify(mod.pyramid, args, expected, output=True)

Q8_CASES = [
    ((1,), '*'),
    ((2,), '***\n *'),
    ((4,), '*******\n *****\n  ***\n   *'),
    ((5,), '*********\n *******\n  *****\n   ***\n    *'),
]


@pytest.mark.parametrize("args, expected", Q8_CASES)
def test_q08_inverted_pyramid(args, expected):
    verify(mod.inverted_pyramid, args, expected, output=True)

Q9_CASES = [
    ((1,), '*'),
    ((2,), ' *\n***\n *'),
    ((4,), '   *\n  ***\n *****\n*******\n *****\n  ***\n   *'),
    ((5,), '    *\n   ***\n  *****\n *******\n*********\n *******\n  *****\n   ***\n    *'),
]


@pytest.mark.parametrize("args, expected", Q9_CASES)
def test_q09_diamond(args, expected):
    verify(mod.diamond, args, expected, output=True)

Q10_CASES = [
    ((1,), '*'),
    ((2,), ' *\n***'),
    ((4,), '   *\n  * *\n *   *\n*******'),
    ((5,), '    *\n   * *\n  *   *\n *     *\n*********'),
]


@pytest.mark.parametrize("args, expected", Q10_CASES)
def test_q10_hollow_pyramid(args, expected):
    verify(mod.hollow_pyramid, args, expected, output=True)

Q11_CASES = [
    ((1,), '**\n**'),
    ((2,), '*  *\n****\n****\n*  *'),
    ((4,), '*      *\n**    **\n***  ***\n********\n********\n***  ***\n**    **\n*      *'),
    ((5,), '*        *\n**      **\n***    ***\n****  ****\n**********\n**********\n****  ****\n***    ***\n**      **\n*        *'),
]


@pytest.mark.parametrize("args, expected", Q11_CASES)
def test_q11_butterfly(args, expected):
    verify(mod.butterfly, args, expected, output=True)

Q12_CASES = [
    ((3,), '* *\n * \n* *\n\n * \n***\n * '),
    ((5,), '*   *\n * * \n  *  \n * * \n*   *\n\n  *  \n  *  \n*****\n  *  \n  *  '),
    ((7,), '*     *\n *   * \n  * *  \n   *   \n  * *  \n *   * \n*     *\n\n   *   \n   *   \n   *   \n*******\n   *   \n   *   \n   *   '),
]


@pytest.mark.parametrize("args, expected", Q12_CASES)
def test_q12_x_and_plus(args, expected):
    verify(mod.x_and_plus, args, expected, output=True)

Q13_CASES = [
    ((1,), '1'),
    ((2,), '1\n1 2'),
    ((4,), '1\n1 2\n1 2 3\n1 2 3 4'),
    ((5,), '1\n1 2\n1 2 3\n1 2 3 4\n1 2 3 4 5'),
]


@pytest.mark.parametrize("args, expected", Q13_CASES)
def test_q13_number_triangle(args, expected):
    verify(mod.number_triangle, args, expected, output=True)

Q14_CASES = [
    ((1,), '1'),
    ((2,), '1\n2 3'),
    ((4,), '1\n2 3\n4 5 6\n7 8 9 10'),
    ((5,), '1\n2 3\n4 5 6\n7 8 9 10\n11 12 13 14 15'),
]


@pytest.mark.parametrize("args, expected", Q14_CASES)
def test_q14_floyd(args, expected):
    verify(mod.floyd, args, expected, output=True)

Q15_CASES = [
    ((1,), '1'),
    ((2,), '1\n22'),
    ((4,), '1\n22\n333\n4444'),
    ((5,), '1\n22\n333\n4444\n55555'),
]


@pytest.mark.parametrize("args, expected", Q15_CASES)
def test_q15_repeat_numbers(args, expected):
    verify(mod.repeat_numbers, args, expected, output=True)

Q16_CASES = [
    ((1,), '1'),
    ((3,), '321\n32\n3'),
    ((5,), '54321\n5432\n543\n54\n5'),
]


@pytest.mark.parametrize("args, expected", Q16_CASES)
def test_q16_falling_numbers(args, expected):
    verify(mod.falling_numbers, args, expected, output=True)

Q17_CASES = [
    ((1,), '1'),
    ((2,), '1\n0 1'),
    ((4,), '1\n0 1\n1 0 1\n0 1 0 1'),
    ((5,), '1\n0 1\n1 0 1\n0 1 0 1\n1 0 1 0 1'),
]


@pytest.mark.parametrize("args, expected", Q17_CASES)
def test_q17_zero_one(args, expected):
    verify(mod.zero_one, args, expected, output=True)

Q18_CASES = [
    ((1,), '1'),
    ((2,), ' 1\n1 1'),
    ((4,), '   1\n  1 1\n 1 2 1\n1 3 3 1'),
    ((5,), '    1\n   1 1\n  1 2 1\n 1 3 3 1\n1 4 6 4 1'),
]


@pytest.mark.parametrize("args, expected", Q18_CASES)
def test_q18_pascal(args, expected):
    verify(mod.pascal, args, expected, output=True)

Q19_CASES = [
    ((1,), '1'),
    ((2,), ' 1\n121'),
    ((4,), '   1\n  121\n 12321\n1234321'),
    ((5,), '    1\n   121\n  12321\n 1234321\n123454321'),
]


@pytest.mark.parametrize("args, expected", Q19_CASES)
def test_q19_number_palindrome(args, expected):
    verify(mod.number_palindrome, args, expected, output=True)

Q20_CASES = [
    ((1,), 'A'),
    ((2,), 'A\nA B'),
    ((4,), 'A\nA B\nA B C\nA B C D'),
    ((5,), 'A\nA B\nA B C\nA B C D\nA B C D E'),
]


@pytest.mark.parametrize("args, expected", Q20_CASES)
def test_q20_alphabet_triangle(args, expected):
    verify(mod.alphabet_triangle, args, expected, output=True)

Q21_CASES = [
    ((1,), 'A'),
    ((2,), 'A\nBB'),
    ((4,), 'A\nBB\nCCC\nDDDD'),
    ((5,), 'A\nBB\nCCC\nDDDD\nEEEEE'),
]


@pytest.mark.parametrize("args, expected", Q21_CASES)
def test_q21_repeat_letters(args, expected):
    verify(mod.repeat_letters, args, expected, output=True)

Q22_CASES = [
    ((1,), 'A'),
    ((2,), ' A\nABA'),
    ((4,), '   A\n  ABA\n ABCBA\nABCDCBA'),
    ((5,), '    A\n   ABA\n  ABCBA\n ABCDCBA\nABCDEDCBA'),
]


@pytest.mark.parametrize("args, expected", Q22_CASES)
def test_q22_letter_pyramid(args, expected):
    verify(mod.letter_pyramid, args, expected, output=True)
