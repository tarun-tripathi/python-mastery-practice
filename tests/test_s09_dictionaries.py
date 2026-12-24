"""Tests for section 9: Dictionaries."""
import pytest

from helpers import load, verify

mod = load("s09_dictionaries")

Q1_CASES = [
    (({},), []),
    (({'a': 1},), ['a']),
    (({'a': 10, 'b': 45, 'c': 20},), ['a', 'b', 'c']),
    (({'c': 3, 'a': 1, 'b': 2},), ['c', 'a', 'b']),
    (({'x': 0, 'y': -5, 'z': 0},), ['x', 'y', 'z']),
]


@pytest.mark.parametrize("args, expected", Q1_CASES)
def test_q01_dict_keys_list(args, expected):
    verify(mod.dict_keys_list, args, expected)

Q2_CASES = [
    (({},), []),
    (({'a': 1},), [1]),
    (({'a': 10, 'b': 45, 'c': 20},), [10, 45, 20]),
    (({'c': 3, 'a': 1, 'b': 2},), [3, 1, 2]),
    (({'x': 0, 'y': -5, 'z': 0},), [0, -5, 0]),
]


@pytest.mark.parametrize("args, expected", Q2_CASES)
def test_q02_dict_values_list(args, expected):
    verify(mod.dict_values_list, args, expected)

Q3_CASES = [
    (({},), []),
    (({'a': 1},), [('a', 1)]),
    (({'a': 10, 'b': 45, 'c': 20},), [('a', 10), ('b', 45), ('c', 20)]),
    (({'c': 3, 'a': 1, 'b': 2},), [('c', 3), ('a', 1), ('b', 2)]),
    (({'x': 0, 'y': -5, 'z': 0},), [('x', 0), ('y', -5), ('z', 0)]),
]


@pytest.mark.parametrize("args, expected", Q3_CASES)
def test_q03_dict_pairs(args, expected):
    verify(mod.dict_pairs, args, expected)

Q4_CASES = [
    (({},), ([], [])),
    (({'a': 1},), (['a'], [1])),
    (({'a': 10, 'b': 45, 'c': 20},), (['a', 'b', 'c'], [10, 45, 20])),
    (({'c': 3, 'a': 1, 'b': 2},), (['c', 'a', 'b'], [3, 1, 2])),
    (({'x': 0, 'y': -5, 'z': 0},), (['x', 'y', 'z'], [0, -5, 0])),
]


@pytest.mark.parametrize("args, expected", Q4_CASES)
def test_q04_keys_and_values(args, expected):
    verify(mod.keys_and_values, args, expected)

Q5_CASES = [
    (({}, 'a'), False),
    (({'a': 1}, 'a'), True),
    (({'a': 1}, 'b'), False),
    (({'a': 1}, 1), False),
    (({0: 5}, 0), True),
]


@pytest.mark.parametrize("args, expected", Q5_CASES)
def test_q05_key_exists(args, expected):
    verify(mod.key_exists, args, expected)

Q6_CASES = [
    (({},), 0),
    (({'a': 1},), 1),
    (({'a': 10, 'b': 45, 'c': 20},), 75),
    (({'c': 3, 'a': 1, 'b': 2},), 6),
    (({'x': 0, 'y': -5, 'z': 0},), -5),
]


@pytest.mark.parametrize("args, expected", Q6_CASES)
def test_q06_values_total(args, expected):
    verify(mod.values_total, args, expected)

Q7_CASES = [
    (({},), None),
    (({'a': 1},), 1.0),
    (({'a': 10, 'b': 45, 'c': 20},), 25.0),
    (({'c': 3, 'a': 1, 'b': 2},), 2.0),
    (({'x': 0, 'y': -5, 'z': 0},), -1.6666666666666667),
]


@pytest.mark.parametrize("args, expected", Q7_CASES)
def test_q07_values_average(args, expected):
    verify(mod.values_average, args, expected)

Q8_CASES = [
    (({'a': 1},), 'a'),
    (({'a': 10, 'b': 45, 'c': 20},), 'b'),
    (({'c': 3, 'a': 1, 'b': 2},), 'c'),
    (({'x': 0, 'y': -5, 'z': 0},), 'x'),
]


@pytest.mark.parametrize("args, expected", Q8_CASES)
def test_q08_max_key(args, expected):
    verify(mod.max_key, args, expected)

Q9_CASES = [
    (({'a': 1},), 'a'),
    (({'a': 10, 'b': 45, 'c': 20},), 'a'),
    (({'c': 3, 'a': 1, 'b': 2},), 'a'),
    (({'x': 0, 'y': -5, 'z': 0},), 'y'),
]


@pytest.mark.parametrize("args, expected", Q9_CASES)
def test_q09_min_key(args, expected):
    verify(mod.min_key, args, expected)

Q10_CASES = [
    (({}, 0), []),
    (({'a': 1}, 1), []),
    (({'a': 10, 'b': 45, 'c': 20}, 15), ['b', 'c']),
    (({'a': -1, 'b': 0}, -1), ['b']),
    (({'a': 1}, 5), []),
]


@pytest.mark.parametrize("args, expected", Q10_CASES)
def test_q10_keys_above(args, expected):
    verify(mod.keys_above, args, expected)

Q11_CASES = [
    ((0,), {}),
    ((1,), {1: 1}),
    ((3,), {1: 1, 2: 4, 3: 9}),
    ((5,), {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}),
]


@pytest.mark.parametrize("args, expected", Q11_CASES)
def test_q11_square_dict(args, expected):
    verify(mod.square_dict, args, expected)

Q12_CASES = [
    (([], []), {}),
    ((['a'], [1]), {'a': 1}),
    ((['name', 'age', 'city'], ['Tarun', 22, 'Bhopal']), {'name': 'Tarun', 'age': 22, 'city': 'Bhopal'}),
    ((['a', 'b'], [1]), {'a': 1}),
    ((['a', 'a'], [1, 2]), {'a': 2}),
]


@pytest.mark.parametrize("args, expected", Q12_CASES)
def test_q12_make_dict(args, expected):
    verify(mod.make_dict, args, expected)

Q13_CASES = [
    (({},), {}),
    (({'a': 1},), {1: 'a'}),
    (({'a': 1, 'b': 2, 'c': 3},), {1: 'a', 2: 'b', 3: 'c'}),
    (({1: 'x'},), {'x': 1}),
]


@pytest.mark.parametrize("args, expected", Q13_CASES)
def test_q13_invert(args, expected):
    verify(mod.invert, args, expected)

Q14_CASES = [
    (({}, {}), {}),
    (({'a': 1}, {}), {'a': 1}),
    (({}, {'b': 2}), {'b': 2}),
    (({'a': 1, 'b': 2}, {'b': 20, 'c': 3}), {'a': 1, 'b': 20, 'c': 3}),
]


@pytest.mark.parametrize("args, expected", Q14_CASES)
def test_q14_merge_dicts(args, expected):
    verify(mod.merge_dicts, args, expected)

Q15_CASES = [
    (({},), {}),
    (({'a': 1},), {'a': 1}),
    (({'a': 10, 'b': 45, 'c': 20},), {'a': 10, 'b': 45, 'c': 20}),
    (({'c': 3, 'a': 1, 'b': 2},), {'c': 3, 'a': 1, 'b': 2}),
    (({'x': 0, 'y': -5, 'z': 0},), {'y': -5}),
]


@pytest.mark.parametrize("args, expected", Q15_CASES)
def test_q15_drop_zeros(args, expected):
    verify(mod.drop_zeros, args, expected)

Q16_CASES = [
    (({},), {}),
    (({'a': 1},), {'a': 1}),
    (({'a': 1, 'b': 2, 'c': 1},), {'a': 1, 'b': 2}),
    (({'a': 5, 'b': 5, 'c': 5},), {'a': 5}),
    (({'a': 1, 'b': 2, 'c': 1, 'd': 3, 'e': 2},), {'a': 1, 'b': 2, 'd': 3}),
]


@pytest.mark.parametrize("args, expected", Q16_CASES)
def test_q16_unique_values(args, expected):
    verify(mod.unique_values, args, expected)

Q17_CASES = [
    (({}, {}), []),
    (({'a': 1}, {}), []),
    (({}, {'b': 2}), []),
    (({'a': 1, 'b': 2}, {'b': 20, 'c': 3}), ['b']),
]


@pytest.mark.parametrize("args, expected", Q17_CASES)
def test_q17_shared_keys(args, expected):
    verify(mod.shared_keys, args, expected)

Q18_CASES = [
    (({},), {}),
    (({'a': 1},), {'a': 1}),
    (({'a': 10, 'b': 45, 'c': 20},), {'a': 10, 'b': 45, 'c': 20}),
    (({'c': 3, 'a': 1, 'b': 2},), {'a': 1, 'b': 2, 'c': 3}),
    (({'x': 0, 'y': -5, 'z': 0},), {'x': 0, 'y': -5, 'z': 0}),
]


@pytest.mark.parametrize("args, expected", Q18_CASES)
def test_q18_sort_by_key(args, expected):
    verify(mod.sort_by_key, args, expected, ordered=True)

Q19_CASES = [
    (({},), {}),
    (({'a': 1},), {'a': 1}),
    (({'a': 10, 'b': 45, 'c': 20},), {'a': 10, 'c': 20, 'b': 45}),
    (({'c': 3, 'a': 1, 'b': 2},), {'a': 1, 'b': 2, 'c': 3}),
    (({'x': 0, 'y': -5, 'z': 0},), {'y': -5, 'x': 0, 'z': 0}),
]


@pytest.mark.parametrize("args, expected", Q19_CASES)
def test_q19_sort_by_value(args, expected):
    verify(mod.sort_by_value, args, expected, ordered=True)

Q20_CASES = [
    (('',), {}),
    (('a',), {'a': 1}),
    (('banana',), {'b': 1, 'a': 3, 'n': 2}),
    (('Hello World',), {'H': 1, 'e': 1, 'l': 3, 'o': 2, ' ': 1, 'W': 1, 'r': 1, 'd': 1}),
    (('Aa Bb',), {'A': 1, 'a': 1, ' ': 1, 'B': 1, 'b': 1}),
]


@pytest.mark.parametrize("args, expected", Q20_CASES)
def test_q20_char_count(args, expected):
    verify(mod.char_count, args, expected)

Q21_CASES = [
    (('',), {}),
    (('a',), {'a': 1}),
    (('banana',), {'b': 1, 'a': 3, 'n': 2}),
    (('Hello World',), {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}),
    (('Aa Bb',), {'a': 2, 'b': 2}),
]


@pytest.mark.parametrize("args, expected", Q21_CASES)
def test_q21_char_count_clean(args, expected):
    verify(mod.char_count_clean, args, expected)

Q22_CASES = [
    (([],), {}),
    (([1],), {1: 1}),
    (([1, 2, 2, 3, 3, 3],), {1: 1, 2: 2, 3: 3}),
    ((['a', 'b', 'a'],), {'a': 2, 'b': 1}),
]


@pytest.mark.parametrize("args, expected", Q22_CASES)
def test_q22_count_elements(args, expected):
    verify(mod.count_elements, args, expected)

Q23_CASES = [
    (([],), {'even': [], 'odd': []}),
    (([1],), {'even': [], 'odd': [1]}),
    (([2],), {'even': [2], 'odd': []}),
    (([1, 2, 3, 4],), {'even': [2, 4], 'odd': [1, 3]}),
    (([-1, 0],), {'even': [0], 'odd': [-1]}),
]


@pytest.mark.parametrize("args, expected", Q23_CASES)
def test_q23_group_parity(args, expected):
    verify(mod.group_parity, args, expected)

Q24_CASES = [
    (([],), {}),
    (([''],), {'': 0}),
    ((['a'],), {'a': 1}),
    ((['hi', 'hello'],), {'hi': 2, 'hello': 5}),
]


@pytest.mark.parametrize("args, expected", Q24_CASES)
def test_q24_word_lengths(args, expected):
    verify(mod.word_lengths, args, expected)

Q25_CASES = [
    (({},), []),
    (({'A': 34},), []),
    (({'A': 35},), ['A']),
    (({'A': 90, 'B': 10, 'C': 50},), ['A', 'C']),
]


@pytest.mark.parametrize("args, expected", Q25_CASES)
def test_q25_passed_students(args, expected):
    verify(mod.passed_students, args, expected)

Q26_CASES = [
    (({},), {}),
    (({'pen': 10},), {'pen': 9.0}),
    (({'bag': 1000, 'book': 250},), {'bag': 900.0, 'book': 225.0}),
    (({'free': 0},), {'free': 0.0}),
]


@pytest.mark.parametrize("args, expected", Q26_CASES)
def test_q26_discount_prices(args, expected):
    verify(mod.discount_prices, args, expected)

Q27_CASES = [
    (({},), {}),
    (({'A': []},), {'A': 0}),
    (({'A': [10, 20, 30]},), {'A': 60}),
    (({'A': [1], 'B': [99, 1]},), {'A': 1, 'B': 100}),
]


@pytest.mark.parametrize("args, expected", Q27_CASES)
def test_q27_student_totals(args, expected):
    verify(mod.student_totals, args, expected)

Q28_CASES = [
    (({},), []),
    (({'Asha': {'age': 25, 'department': 'IT', 'salary': 50000}},), ['Asha: 25, IT, 50000']),
    (({'A': {'age': 30, 'department': 'HR', 'salary': 1}, 'B': {'age': 41, 'department': 'Ops', 'salary': 2}},), ['A: 30, HR, 1', 'B: 41, Ops, 2']),
]


@pytest.mark.parametrize("args, expected", Q28_CASES)
def test_q28_employee_lines(args, expected):
    verify(mod.employee_lines, args, expected)

Q29_CASES = [
    (([],), []),
    ((['a'],), [['a']]),
    ((['eat', 'tea', 'tan', 'nat'],), [['eat', 'tea'], ['tan', 'nat']]),
    ((['ab', 'ba', 'abc'],), [['ab', 'ba'], ['abc']]),
    ((['x', 'x'],), [['x', 'x']]),
]


@pytest.mark.parametrize("args, expected", Q29_CASES)
def test_q29_group_anagrams(args, expected):
    verify(mod.group_anagrams, args, expected)
