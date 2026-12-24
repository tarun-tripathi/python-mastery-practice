"""Tests for section 14: Built-in Methods (use built-ins only)."""
import pytest

from helpers import load, verify

mod = load("s14_built_in_methods")

Q1_CASES = [
    (('',), ''),
    (('a',), 'A'),
    (('  tarun kumar ',), 'Tarun Kumar'),
    (('ASHA RAI',), 'Asha Rai'),
    ((' x ',), 'X'),
]


@pytest.mark.parametrize("args, expected", Q1_CASES)
def test_q01_clean_name(args, expected):
    verify(mod.clean_name, args, expected)

Q2_CASES = [
    (('',), ''),
    (('   ',), ''),
    (('Python',), 'Python'),
    (('  I   love  Python ',), 'I-love-Python'),
    (('an owl sat up early',), 'an-owl-sat-up-early'),
    (('Apple is Orange',), 'Apple-is-Orange'),
]


@pytest.mark.parametrize("args, expected", Q2_CASES)
def test_q02_hyphenate(args, expected):
    verify(mod.hyphenate, args, expected)

Q3_CASES = [
    (('',), ''),
    (('bad',), 'good'),
    (('not bad at all',), 'not good at all'),
    (('badbad',), 'goodgood'),
    (('Bad',), 'Bad'),
    (('good',), 'good'),
]


@pytest.mark.parametrize("args, expected", Q3_CASES)
def test_q03_fix_words(args, expected):
    verify(mod.fix_words, args, expected)

Q5_CASES = [
    (('', 'a'), 0),
    (('banana', 'an'), 2),
    (('aaaa', 'aa'), 2),
    (('abc', 'z'), 0),
    (('abc', 'abc'), 1),
]


@pytest.mark.parametrize("args, expected", Q5_CASES)
def test_q05_count_sub(args, expected):
    verify(mod.count_sub, args, expected)

Q9_CASES = [
    (('',), '000000'),
    (('0',), '000000'),
    (('42',), '000042'),
    (('123456',), '123456'),
    (('1234567',), '1234567'),
]


@pytest.mark.parametrize("args, expected", Q9_CASES)
def test_q09_invoice(args, expected):
    verify(mod.invoice, args, expected)

Q30_CASES = [
    (([],), {}),
    ((['a'],), {'a': ['a']}),
    ((['apple', 'banana', 'avocado'],), {'a': ['apple', 'avocado'], 'b': ['banana']}),
    ((['Ab', 'ab'],), {'A': ['Ab'], 'a': ['ab']}),
]


@pytest.mark.parametrize("args, expected", Q30_CASES)
def test_q30_group_by_letter(args, expected):
    verify(mod.group_by_letter, args, expected)

Q31_CASES = [
    (([],), {}),
    ((['A'],), {'A': 0}),
    ((['A', 'B'],), {'A': 0, 'B': 0}),
    ((['A', 'A'],), {'A': 0}),
]


@pytest.mark.parametrize("args, expected", Q31_CASES)
def test_q31_zero_scores(args, expected):
    verify(mod.zero_scores, args, expected)

Q33_CASES = [
    (([0],), (1, 0, 0, 0)),
    (([50, 60],), (2, 110, 60, 50)),
    (([90, 35, 100, 0],), (4, 225, 100, 0)),
    (([7, 7],), (2, 14, 7, 7)),
]


@pytest.mark.parametrize("args, expected", Q33_CASES)
def test_q33_marks_summary(args, expected):
    verify(mod.marks_summary, args, expected)

Q34_CASES = [
    (({'a': 1},), 'a'),
    (({'a': 10, 'b': 45, 'c': 20},), 'b'),
    (({'c': 3, 'a': 1, 'b': 2},), 'c'),
    (({'x': 0, 'y': -5, 'z': 0},), 'x'),
]


@pytest.mark.parametrize("args, expected", Q34_CASES)
def test_q34_top_key(args, expected):
    verify(mod.top_key, args, expected)

Q35_CASES = [
    (([],), []),
    ((['a'],), [(1, 'a')]),
    ((['a', 'b', 'c'],), [(1, 'a'), (2, 'b'), (3, 'c')]),
]


@pytest.mark.parametrize("args, expected", Q35_CASES)
def test_q35_numbered(args, expected):
    verify(mod.numbered, args, expected)

Q36_CASES = [
    (([], []), {}),
    ((['a'], [1]), {'a': 1}),
    ((['name', 'age', 'city'], ['Tarun', 22, 'Bhopal']), {'name': 'Tarun', 'age': 22, 'city': 'Bhopal'}),
    ((['a', 'b'], [1]), {'a': 1}),
    ((['a', 'a'], [1, 2]), {'a': 2}),
]


@pytest.mark.parametrize("args, expected", Q36_CASES)
def test_q36_marks_dict(args, expected):
    verify(mod.marks_dict, args, expected)

Q37_CASES = [
    (([],), (False, True)),
    (([0],), (False, False)),
    (([1],), (True, True)),
    (([-1, 2],), (True, False)),
    (([1, 2, 3],), (True, True)),
    (([-1, -2],), (False, False)),
]


@pytest.mark.parametrize("args, expected", Q37_CASES)
def test_q37_any_all_positive(args, expected):
    verify(mod.any_all_positive, args, expected)
