"""Tests for section 7: Strings."""
import pytest

from helpers import load, verify

mod = load("s07_strings")

Q1_CASES = [
    (('',), []),
    (('a',), ['a']),
    (('abc',), ['a', 'b', 'c']),
    (('Hello World',), ['H', 'e', 'l', 'l', 'o', ' ', 'W', 'o', 'r', 'l', 'd']),
    (('a b  c',), ['a', ' ', 'b', ' ', ' ', 'c']),
    (('12@Z',), ['1', '2', '@', 'Z']),
]


@pytest.mark.parametrize("args, expected", Q1_CASES)
def test_q01_chars(args, expected):
    verify(mod.chars, args, expected)

Q2_CASES = [
    (('',), []),
    (('a',), [(0, 'a')]),
    (('abc',), [(0, 'a'), (1, 'b'), (2, 'c')]),
    (('Hello World',), [(0, 'H'), (1, 'e'), (2, 'l'), (3, 'l'), (4, 'o'), (5, ' '), (6, 'W'), (7, 'o'), (8, 'r'), (9, 'l'), (10, 'd')]),
    (('a b  c',), [(0, 'a'), (1, ' '), (2, 'b'), (3, ' '), (4, ' '), (5, 'c')]),
    (('12@Z',), [(0, '1'), (1, '2'), (2, '@'), (3, 'Z')]),
]


@pytest.mark.parametrize("args, expected", Q2_CASES)
def test_q02_with_index(args, expected):
    verify(mod.with_index, args, expected)

Q3_CASES = [
    (('',), ''),
    (('a',), 'a'),
    (('abc',), 'ac'),
    (('Hello World',), 'HloWrd'),
    (('a b  c',), 'ab '),
    (('12@Z',), '1@'),
]


@pytest.mark.parametrize("args, expected", Q3_CASES)
def test_q03_even_positions(args, expected):
    verify(mod.even_positions, args, expected)

Q4_CASES = [
    (('',), ''),
    (('a',), ''),
    (('abc',), 'b'),
    (('Hello World',), 'el ol'),
    (('a b  c',), '  c'),
    (('12@Z',), '2Z'),
]


@pytest.mark.parametrize("args, expected", Q4_CASES)
def test_q04_odd_positions(args, expected):
    verify(mod.odd_positions, args, expected)

Q5_CASES = [
    (('',), []),
    (('a',), [97]),
    (('abc',), [97, 98, 99]),
    (('Hello World',), [72, 101, 108, 108, 111, 32, 87, 111, 114, 108, 100]),
    (('a b  c',), [97, 32, 98, 32, 32, 99]),
    (('12@Z',), [49, 50, 64, 90]),
]


@pytest.mark.parametrize("args, expected", Q5_CASES)
def test_q05_ascii_values(args, expected):
    verify(mod.ascii_values, args, expected)

Q6_CASES = [
    (('',), 0),
    (('a',), 1),
    (('abc',), 3),
    (('Hello World',), 11),
    (('a b  c',), 6),
    (('12@Z',), 4),
]


@pytest.mark.parametrize("args, expected", Q6_CASES)
def test_q06_str_length(args, expected):
    verify(mod.str_length, args, expected)

Q7_CASES = [
    (('', 'a'), -1),
    (('a', 'a'), 0),
    (('banana', 'a'), 1),
    (('banana', 'n'), 2),
    (('banana', 'b'), 0),
    (('banana', 'z'), -1),
    (('Banana', 'b'), -1),
]


@pytest.mark.parametrize("args, expected", Q7_CASES)
def test_q07_first_index(args, expected):
    verify(mod.first_index, args, expected)

Q8_CASES = [
    (('', 'a'), -1),
    (('a', 'a'), 0),
    (('banana', 'a'), 5),
    (('banana', 'n'), 4),
    (('banana', 'b'), 0),
    (('banana', 'z'), -1),
    (('Banana', 'b'), -1),
]


@pytest.mark.parametrize("args, expected", Q8_CASES)
def test_q08_last_index(args, expected):
    verify(mod.last_index, args, expected)

Q9_CASES = [
    (('',), []),
    (('a',), ['a']),
    (('ab',), ['a', 'ab', 'b']),
    (('abc',), ['a', 'ab', 'abc', 'b', 'bc', 'c']),
    (('aaa',), ['a', 'aa', 'aaa', 'a', 'aa', 'a']),
]


@pytest.mark.parametrize("args, expected", Q9_CASES)
def test_q09_substrings(args, expected):
    verify(mod.substrings, args, expected)

Q10_CASES = [
    (('',), (0, 0)),
    (('a',), (1, 0)),
    (('AEIOU',), (5, 0)),
    (('rhythm',), (0, 6)),
    (('Hello World!',), (3, 7)),
    (('a1 b2 @E',), (2, 1)),
    (('  Apple   is  Orange ',), (6, 7)),
]


@pytest.mark.parametrize("args, expected", Q10_CASES)
def test_q10_count_vc(args, expected):
    verify(mod.count_vc, args, expected)

Q11_CASES = [
    (('',), (0, 0)),
    (('a',), (0, 1)),
    (('AEIOU',), (5, 0)),
    (('rhythm',), (0, 6)),
    (('Hello World!',), (2, 8)),
    (('a1 b2 @E',), (1, 2)),
    (('  Apple   is  Orange ',), (2, 11)),
]


@pytest.mark.parametrize("args, expected", Q11_CASES)
def test_q11_count_case(args, expected):
    verify(mod.count_case, args, expected)

Q12_CASES = [
    (('',), (0, 0, 0, 0)),
    (('a',), (1, 0, 0, 0)),
    (('AEIOU',), (5, 0, 0, 0)),
    (('rhythm',), (6, 0, 0, 0)),
    (('Hello World!',), (10, 0, 1, 1)),
    (('a1 b2 @E',), (3, 2, 2, 1)),
    (('  Apple   is  Orange ',), (13, 0, 8, 0)),
]


@pytest.mark.parametrize("args, expected", Q12_CASES)
def test_q12_count_types(args, expected):
    verify(mod.count_types, args, expected)

Q13_CASES = [
    (('',), 0),
    (('a',), 0),
    (('AEIOU',), 0),
    (('rhythm',), 0),
    (('Hello World!',), 1),
    (('a1 b2 @E',), 2),
    (('  Apple   is  Orange ',), 8),
]


@pytest.mark.parametrize("args, expected", Q13_CASES)
def test_q13_count_spaces(args, expected):
    verify(mod.count_spaces, args, expected)

Q14_CASES = [
    (('',), 0),
    (('   ',), 0),
    (('Python',), 1),
    (('  I   love  Python ',), 3),
    (('an owl sat up early',), 5),
    (('Apple is Orange',), 3),
]


@pytest.mark.parametrize("args, expected", Q14_CASES)
def test_q14_count_words(args, expected):
    verify(mod.count_words, args, expected)

Q15_CASES = [
    (('', 'a'), 0),
    (('a', 'a'), 1),
    (('banana', 'a'), 3),
    (('banana', 'n'), 2),
    (('banana', 'b'), 1),
    (('banana', 'z'), 0),
    (('Banana', 'b'), 0),
]


@pytest.mark.parametrize("args, expected", Q15_CASES)
def test_q15_count_char(args, expected):
    verify(mod.count_char, args, expected)

Q16_CASES = [
    (('',), 0),
    (('   ',), 0),
    (('Python',), 0),
    (('  I   love  Python ',), 1),
    (('an owl sat up early',), 4),
    (('Apple is Orange',), 3),
]


@pytest.mark.parametrize("args, expected", Q16_CASES)
def test_q16_vowel_words(args, expected):
    verify(mod.vowel_words, args, expected)

Q17_CASES = [
    (('',), 0),
    (('abc',), 0),
    (('0',), 0),
    (('a1b2c3',), 6),
    (('99',), 18),
    (('x10y5',), 6),
]


@pytest.mark.parametrize("args, expected", Q17_CASES)
def test_q17_string_digit_sum(args, expected):
    verify(mod.string_digit_sum, args, expected)

Q18_CASES = [
    (('', ''), 0),
    (('abc', ''), 0),
    (('abc', 'xyz'), 0),
    (('aabb', 'ab'), 2),
    (('hello', 'world'), 2),
    (('A', 'a'), 0),
]


@pytest.mark.parametrize("args, expected", Q18_CASES)
def test_q18_common_count(args, expected):
    verify(mod.common_count, args, expected)

Q19_CASES = [
    (('',), ''),
    (('a',), 'a'),
    (('ab',), 'ba'),
    (('hello',), 'olleh'),
    (('madam',), 'madam'),
    (('A b1',), '1b A'),
]


@pytest.mark.parametrize("args, expected", Q19_CASES)
def test_q19_reverse_string(args, expected):
    verify(mod.reverse_string, args, expected)

Q20_CASES = [
    (('',), ''),
    (('a',), 'a'),
    (('hello',), 'olleh'),
    (('I love Python',), 'I evol nohtyP'),
    (('ab cd',), 'ba dc'),
]


@pytest.mark.parametrize("args, expected", Q20_CASES)
def test_q20_reverse_each_word(args, expected):
    verify(mod.reverse_each_word, args, expected)

Q21_CASES = [
    (('',), ''),
    (('a',), 'A'),
    (('Z',), 'Z'),
    (('Python',), 'PYTHON'),
    (('hELLO 123 @',), 'HELLO 123 @'),
    (('already UPPER',), 'ALREADY UPPER'),
]


@pytest.mark.parametrize("args, expected", Q21_CASES)
def test_q21_to_upper(args, expected):
    verify(mod.to_upper, args, expected)

Q22_CASES = [
    (('',), ''),
    (('a',), 'a'),
    (('Z',), 'z'),
    (('Python',), 'python'),
    (('hELLO 123 @',), 'hello 123 @'),
    (('already UPPER',), 'already upper'),
]


@pytest.mark.parametrize("args, expected", Q22_CASES)
def test_q22_to_lower(args, expected):
    verify(mod.to_lower, args, expected)

Q23_CASES = [
    (('',), ''),
    (('a',), 'A'),
    (('Z',), 'z'),
    (('Python',), 'pYTHON'),
    (('hELLO 123 @',), 'Hello 123 @'),
    (('already UPPER',), 'ALREADY upper'),
]


@pytest.mark.parametrize("args, expected", Q23_CASES)
def test_q23_toggle_case(args, expected):
    verify(mod.toggle_case, args, expected)

Q24_CASES = [
    (('',), ''),
    (('a',), 'A'),
    (('hello world',), 'Hello World'),
    (('i love pYTHON',), 'I Love PYTHON'),
    (('  two  spaces',), '  Two  Spaces'),
    (('9 lives',), '9 Lives'),
]


@pytest.mark.parametrize("args, expected", Q24_CASES)
def test_q24_capitalize_words(args, expected):
    verify(mod.capitalize_words, args, expected)

Q25_CASES = [
    (('',), ''),
    (('a',), 'A'),
    (('ab',), 'Ab'),
    (('python',), 'PyThOn'),
    (('a b c',), 'A B C'),
]


@pytest.mark.parametrize("args, expected", Q25_CASES)
def test_q25_alternate_case(args, expected):
    verify(mod.alternate_case, args, expected)

Q26_CASES = [
    (('',), ''),
    (('a',), ''),
    (('AEIOU',), ''),
    (('Hello World',), 'Hll Wrld'),
    (('a1 b2!@3',), '1 b2!@3'),
    (('   ',), '   '),
    (('rhythm',), 'rhythm'),
]


@pytest.mark.parametrize("args, expected", Q26_CASES)
def test_q26_remove_vowels(args, expected):
    verify(mod.remove_vowels, args, expected)

Q27_CASES = [
    (('',), ''),
    (('a',), 'a'),
    (('AEIOU',), 'AEIOU'),
    (('Hello World',), 'HelloWorld'),
    (('a1 b2!@3',), 'a1b2!@3'),
    (('   ',), ''),
    (('rhythm',), 'rhythm'),
]


@pytest.mark.parametrize("args, expected", Q27_CASES)
def test_q27_remove_spaces(args, expected):
    verify(mod.remove_spaces, args, expected)

Q28_CASES = [
    (('',), ''),
    (('a',), 'a'),
    (('AEIOU',), 'AEIOU'),
    (('Hello World',), 'Hello World'),
    (('a1 b2!@3',), 'a b!@'),
    (('   ',), '   '),
    (('rhythm',), 'rhythm'),
]


@pytest.mark.parametrize("args, expected", Q28_CASES)
def test_q28_remove_digits(args, expected):
    verify(mod.remove_digits, args, expected)

Q29_CASES = [
    (('',), ''),
    (('a',), 'a'),
    (('AEIOU',), 'AEIOU'),
    (('Hello World',), 'Hello World'),
    (('a1 b2!@3',), 'a1 b23'),
    (('   ',), '   '),
    (('rhythm',), 'rhythm'),
]


@pytest.mark.parametrize("args, expected", Q29_CASES)
def test_q29_remove_special(args, expected):
    verify(mod.remove_special, args, expected)

Q30_CASES = [
    (('',), ''),
    (('a',), ''),
    (('AEIOU',), ''),
    (('Hello World',), ''),
    (('a1 b2!@3',), '123'),
    (('   ',), ''),
    (('rhythm',), ''),
]


@pytest.mark.parametrize("args, expected", Q30_CASES)
def test_q30_extract_digits(args, expected):
    verify(mod.extract_digits, args, expected)

Q31_CASES = [
    (('',), ''),
    (('a',), 'a'),
    (('AEIOU',), 'AEIOU'),
    (('Hello World',), 'Hello-World'),
    (('a1 b2!@3',), 'a1-b2!@3'),
    (('   ',), '---'),
    (('rhythm',), 'rhythm'),
]


@pytest.mark.parametrize("args, expected", Q31_CASES)
def test_q31_spaces_to_hyphen(args, expected):
    verify(mod.spaces_to_hyphen, args, expected)

Q32_CASES = [
    (('',), ''),
    (('a',), 'aa'),
    (('abc',), 'aabbcc'),
    (('a b',), 'aa  bb'),
    (('11',), '1111'),
]


@pytest.mark.parametrize("args, expected", Q32_CASES)
def test_q32_double_chars(args, expected):
    verify(mod.double_chars, args, expected)

Q33_CASES = [
    (('',), ''),
    (('a',), 'a'),
    (('ab',), 'a*b'),
    (('abc',), 'a*b*c'),
    (('hello',), 'h*e*l*l*o'),
]


@pytest.mark.parametrize("args, expected", Q33_CASES)
def test_q33_insert_stars(args, expected):
    verify(mod.insert_stars, args, expected)

Q34_CASES = [
    (('',), ''),
    (('a',), 'a'),
    (('ab',), 'ba'),
    (('hello',), 'oellh'),
    (('aXa',), 'aXa'),
]


@pytest.mark.parametrize("args, expected", Q34_CASES)
def test_q34_swap_ends(args, expected):
    verify(mod.swap_ends, args, expected)

Q35_CASES = [
    (('0',), 0),
    (('7',), 7),
    (('007',), 7),
    (('45678',), 45678),
    (('1000000',), 1000000),
]


@pytest.mark.parametrize("args, expected", Q35_CASES)
def test_q35_str_to_int(args, expected):
    verify(mod.str_to_int, args, expected)

Q36_CASES = [
    (('',), ''),
    (('a',), 'd'),
    (('abc',), 'def'),
    (('xyz',), 'abc'),
    (('XYZ',), 'ABC'),
    (('Hello, World! 123',), 'Khoor, Zruog! 123'),
]


@pytest.mark.parametrize("args, expected", Q36_CASES)
def test_q36_caesar(args, expected):
    verify(mod.caesar, args, expected)

Q37_CASES = [
    (('',), ''),
    (('   ',), ''),
    (('Python',), 'Python'),
    (('  I   love  Python ',), 'Python love I'),
    (('an owl sat up early',), 'early up sat owl an'),
    (('Apple is Orange',), 'Orange is Apple'),
]


@pytest.mark.parametrize("args, expected", Q37_CASES)
def test_q37_reverse_words(args, expected):
    verify(mod.reverse_words, args, expected)

Q38_CASES = [
    (('',), True),
    (('a',), True),
    (('aa',), True),
    (('ab',), False),
    (('madam',), True),
    (('level',), True),
    (('python',), False),
    (('Madam',), False),
]


@pytest.mark.parametrize("args, expected", Q38_CASES)
def test_q38_is_pal_string(args, expected):
    verify(mod.is_pal_string, args, expected)

Q39_CASES = [
    (('',), False),
    (('0',), True),
    (('123',), True),
    (('12a',), False),
    (('1 2',), False),
    (('-5',), False),
    (('3.5',), False),
]


@pytest.mark.parametrize("args, expected", Q39_CASES)
def test_q39_only_digits(args, expected):
    verify(mod.only_digits, args, expected)

Q40_CASES = [
    (('', ''), True),
    (('a', 'a'), True),
    (('a', 'A'), False),
    (('abc', 'abd'), False),
    (('ab', 'abc'), False),
    (('abc', 'ab'), False),
]


@pytest.mark.parametrize("args, expected", Q40_CASES)
def test_q40_equal_by_char(args, expected):
    verify(mod.equal_by_char, args, expected)

Q41_CASES = [
    (('python', ''), True),
    (('python', 'py'), True),
    (('python', 'Py'), False),
    (('python', 'python'), True),
    (('py', 'python'), False),
    (('python', 'on'), False),
]


@pytest.mark.parametrize("args, expected", Q41_CASES)
def test_q41_has_prefix(args, expected):
    verify(mod.has_prefix, args, expected)

Q42_CASES = [
    (('python', ''), True),
    (('python', 'py'), False),
    (('python', 'Py'), False),
    (('python', 'python'), True),
    (('py', 'python'), False),
    (('python', 'on'), True),
]


@pytest.mark.parametrize("args, expected", Q42_CASES)
def test_q42_has_suffix(args, expected):
    verify(mod.has_suffix, args, expected)

Q43_CASES = [
    (('', ''), True),
    (('a', 'a'), True),
    (('a', 'b'), False),
    (('listen', 'silent'), True),
    (('Dormitory', 'dirty room'), True),
    (('hello', 'world'), False),
    (('aab', 'abb'), False),
]


@pytest.mark.parametrize("args, expected", Q43_CASES)
def test_q43_is_anagram(args, expected):
    verify(mod.is_anagram, args, expected)

Q44_CASES = [
    (('',), None),
    (('a',), 'a'),
    (('aabb',), None),
    (('swiss',), 'w'),
    (('abcdbae',), 'c'),
    (('abc',), 'a'),
    (('programming',), 'p'),
]


@pytest.mark.parametrize("args, expected", Q44_CASES)
def test_q44_first_unique(args, expected):
    verify(mod.first_unique, args, expected)

Q45_CASES = [
    (('',), None),
    (('a',), None),
    (('aabb',), 'a'),
    (('swiss',), 's'),
    (('abcdbae',), 'b'),
    (('abc',), None),
    (('programming',), 'r'),
]


@pytest.mark.parametrize("args, expected", Q45_CASES)
def test_q45_first_repeat(args, expected):
    verify(mod.first_repeat, args, expected)

Q46_CASES = [
    (('',), ''),
    (('a',), 'a'),
    (('aabb',), 'ab'),
    (('swiss',), 'swi'),
    (('abcdbae',), 'abcde'),
    (('abc',), 'abc'),
    (('programming',), 'progamin'),
]


@pytest.mark.parametrize("args, expected", Q46_CASES)
def test_q46_unique_chars(args, expected):
    verify(mod.unique_chars, args, expected)

Q47_CASES = [
    (('',), ''),
    (('a',), 'a1'),
    (('ab',), 'a1b1'),
    (('aaabbcdddd',), 'a3b2c1d4'),
    (('aabaa',), 'a2b1a2'),
    (('zzzzzzzzzzzz',), 'z12'),
]


@pytest.mark.parametrize("args, expected", Q47_CASES)
def test_q47_compress(args, expected):
    verify(mod.compress, args, expected)

Q48_CASES = [
    (('',), ''),
    (('a',), 'a1'),
    (('aabbabcabc',), 'a4b4c2'),
    (('banana',), 'b1a3n2'),
    (('zzz',), 'z3'),
]


@pytest.mark.parametrize("args, expected", Q48_CASES)
def test_q48_total_frequency(args, expected):
    verify(mod.total_frequency, args, expected)

Q49_CASES = [
    (('a',), 'a'),
    (('I love Python',), 'Python'),
    (('the quick brown fox',), 'quick'),
    (('aa bb cc',), 'aa'),
    (('I love programming in Python',), 'programming'),
]


@pytest.mark.parametrize("args, expected", Q49_CASES)
def test_q49_longest_word(args, expected):
    verify(mod.longest_word, args, expected)

Q50_CASES = [
    (('a',), ('a', 'a')),
    (('I love Python',), ('Python', 'I')),
    (('the quick brown fox',), ('quick', 'the')),
    (('aa bb cc',), ('aa', 'aa')),
    (('I love programming in Python',), ('programming', 'I')),
]


@pytest.mark.parametrize("args, expected", Q50_CASES)
def test_q50_longest_shortest(args, expected):
    verify(mod.longest_shortest, args, expected)

Q51_CASES = [
    (('', ''), True),
    (('a', 'a'), True),
    (('abcd', 'cdab'), True),
    (('abcd', 'dabc'), True),
    (('abcd', 'acbd'), False),
    (('abc', 'ab'), False),
    (('aa', 'a'), False),
]


@pytest.mark.parametrize("args, expected", Q51_CASES)
def test_q51_is_string_rotation(args, expected):
    verify(mod.is_string_rotation, args, expected)
