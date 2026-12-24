"""Tests for section 8: Lists."""
import pytest

from helpers import load, verify

mod = load("s08_lists")

Q1_CASES = [
    (([],), ''),
    (([5],), '5'),
    (([1, 2, 3, 4, 5],), '1\n2\n3\n4\n5'),
    (([-3, 0, 7, -8],), '-3\n0\n7\n-8'),
    (([2, 2, 2],), '2\n2\n2'),
    (([10, 20, 30, 40],), '10\n20\n30\n40'),
]


@pytest.mark.parametrize("args, expected", Q1_CASES)
def test_q01_print_items(args, expected):
    verify(mod.print_items, args, expected, output=True)

Q2_CASES = [
    (([],), 0),
    (([5],), 1),
    (([1, 2, 3, 4, 5],), 5),
    (([-3, 0, 7, -8],), 4),
    (([2, 2, 2],), 3),
    (([10, 20, 30, 40],), 4),
]


@pytest.mark.parametrize("args, expected", Q2_CASES)
def test_q02_list_length(args, expected):
    verify(mod.list_length, args, expected)

Q3_CASES = [
    (([],), 0),
    (([5],), 5),
    (([1, 2, 3, 4, 5],), 15),
    (([-3, 0, 7, -8],), -4),
    (([2, 2, 2],), 6),
    (([10, 20, 30, 40],), 100),
]


@pytest.mark.parametrize("args, expected", Q3_CASES)
def test_q03_list_total(args, expected):
    verify(mod.list_total, args, expected)

Q4_CASES = [
    (([],), None),
    (([5],), 5.0),
    (([1, 2, 3, 4, 5],), 3.0),
    (([-3, 0, 7, -8],), -1.0),
    (([2, 2, 2],), 2.0),
    (([10, 20, 30, 40],), 25.0),
]


@pytest.mark.parametrize("args, expected", Q4_CASES)
def test_q04_average(args, expected):
    verify(mod.average, args, expected)

Q5_CASES = [
    (([],), 1),
    (([5],), 5),
    (([1, 2, 3, 4, 5],), 120),
    (([-3, 0, 7, -8],), 0),
    (([2, 2, 2],), 8),
    (([10, 20, 30, 40],), 240000),
]


@pytest.mark.parametrize("args, expected", Q5_CASES)
def test_q05_list_product(args, expected):
    verify(mod.list_product, args, expected)

Q6_CASES = [
    (([],), 0),
    (([5],), 5),
    (([1, 2, 3, 4, 5],), 9),
    (([-3, 0, 7, -8],), 4),
    (([2, 2, 2],), 4),
    (([10, 20, 30, 40],), 40),
]


@pytest.mark.parametrize("args, expected", Q6_CASES)
def test_q06_sum_even_index(args, expected):
    verify(mod.sum_even_index, args, expected)

Q7_CASES = [
    (([],), 0),
    (([5],), 0),
    (([1, 2, 3, 4, 5],), 6),
    (([-3, 0, 7, -8],), -8),
    (([2, 2, 2],), 2),
    (([10, 20, 30, 40],), 60),
]


@pytest.mark.parametrize("args, expected", Q7_CASES)
def test_q07_sum_odd_index(args, expected):
    verify(mod.sum_odd_index, args, expected)

Q8_CASES = [
    (([],), []),
    (([5],), [5]),
    (([1, 2, 3, 4, 5],), [1, 2, 3, 4, 5]),
    (([-3, 0, 7, -8],), [-3, 0, 7, -8]),
    (([2, 2, 2],), [2, 2, 2]),
    (([10, 20, 30, 40],), [10, 20, 30, 40]),
]


@pytest.mark.parametrize("args, expected", Q8_CASES)
def test_q08_copy_list(args, expected):
    verify(mod.copy_list, args, expected)

Q9_CASES = [
    (([], []), []),
    (([1], []), [1]),
    (([], [2]), [2]),
    (([1, 2, 3], [4, 5, 6]), [1, 2, 3, 4, 5, 6]),
    (([-1, 0], [1, 0]), [-1, 0, 1, 0]),
]


@pytest.mark.parametrize("args, expected", Q9_CASES)
def test_q09_merge_lists(args, expected):
    verify(mod.merge_lists, args, expected)

Q10_CASES = [
    (([],), []),
    (([5],), [25]),
    (([1, 2, 3, 4, 5],), [1, 4, 9, 16, 25]),
    (([-3, 0, 7, -8],), [9, 0, 49, 64]),
    (([2, 2, 2],), [4, 4, 4]),
    (([10, 20, 30, 40],), [100, 400, 900, 1600]),
]


@pytest.mark.parametrize("args, expected", Q10_CASES)
def test_q10_squares_of(args, expected):
    verify(mod.squares_of, args, expected)

Q11_CASES = [
    (([], []), []),
    (([1], [2]), [3]),
    (([1, 2], [3, 4]), [4, 6]),
    (([1, 2, 3], [4, 5, 6]), [5, 7, 9]),
    (([-1, 0, 5], [1, 0, -5]), [0, 0, 0]),
]


@pytest.mark.parametrize("args, expected", Q11_CASES)
def test_q11_add_lists(args, expected):
    verify(mod.add_lists, args, expected)

Q12_CASES = [
    (([], []), []),
    (([1], [2]), [2]),
    (([1, 2], [3, 4]), [3, 8]),
    (([1, 2, 3], [4, 5, 6]), [4, 10, 18]),
    (([-1, 0, 5], [1, 0, -5]), [-1, 0, -25]),
]


@pytest.mark.parametrize("args, expected", Q12_CASES)
def test_q12_multiply_lists(args, expected):
    verify(mod.multiply_lists, args, expected)

Q13_CASES = [
    (([],), []),
    (([5],), [5]),
    (([1, 2, 3, 4, 5],), [1, 3, 6, 10, 15]),
    (([-3, 0, 7, -8],), [-3, -3, 4, -4]),
    (([2, 2, 2],), [2, 4, 6]),
    (([10, 20, 30, 40],), [10, 30, 60, 100]),
]


@pytest.mark.parametrize("args, expected", Q13_CASES)
def test_q13_running_sum(args, expected):
    verify(mod.running_sum, args, expected)

Q14_CASES = [
    (([], []), []),
    (([1], [2]), [1, 2]),
    (([1, 2], [3, 4]), [1, 3, 2, 4]),
    (([1, 2, 3], [4, 5, 6]), [1, 4, 2, 5, 3, 6]),
    (([-1, 0, 5], [1, 0, -5]), [-1, 1, 0, 0, 5, -5]),
]


@pytest.mark.parametrize("args, expected", Q14_CASES)
def test_q14_alternate_merge(args, expected):
    verify(mod.alternate_merge, args, expected)

Q15_CASES = [
    (([], 1), False),
    (([5], 5), True),
    (([1, 2, 3, 2], 2), True),
    (([1, 2, 3], 4), False),
    (([-1, 0, -1], -1), True),
    (([0, 0, 0], 0), True),
]


@pytest.mark.parametrize("args, expected", Q15_CASES)
def test_q15_linear_search(args, expected):
    verify(mod.linear_search, args, expected)

Q16_CASES = [
    (([], 1), -1),
    (([5], 5), 0),
    (([1, 2, 3, 2], 2), 1),
    (([1, 2, 3], 4), -1),
    (([-1, 0, -1], -1), 0),
    (([0, 0, 0], 0), 0),
]


@pytest.mark.parametrize("args, expected", Q16_CASES)
def test_q16_index_of(args, expected):
    verify(mod.index_of, args, expected)

Q17_CASES = [
    (([], 1), -1),
    (([5], 5), 0),
    (([1, 2, 3, 2], 2), 3),
    (([1, 2, 3], 4), -1),
    (([-1, 0, -1], -1), 2),
    (([0, 0, 0], 0), 2),
]


@pytest.mark.parametrize("args, expected", Q17_CASES)
def test_q17_last_index_of(args, expected):
    verify(mod.last_index_of, args, expected)

Q18_CASES = [
    (([], 1), 0),
    (([5], 5), 1),
    (([1, 2, 3, 2], 2), 2),
    (([1, 2, 3], 4), 0),
    (([-1, 0, -1], -1), 2),
    (([0, 0, 0], 0), 3),
]


@pytest.mark.parametrize("args, expected", Q18_CASES)
def test_q18_occurrences(args, expected):
    verify(mod.occurrences, args, expected)

Q19_CASES = [
    (([],), (0, 0)),
    (([5],), (0, 1)),
    (([1, 2, 3, 4, 5],), (2, 3)),
    (([-3, 0, 7, -8],), (2, 2)),
    (([2, 2, 2],), (3, 0)),
    (([10, 20, 30, 40],), (4, 0)),
]


@pytest.mark.parametrize("args, expected", Q19_CASES)
def test_q19_count_even_odd(args, expected):
    verify(mod.count_even_odd, args, expected)

Q20_CASES = [
    (([],), (0, 0)),
    (([5],), (1, 0)),
    (([1, 2, 3, 4, 5],), (5, 0)),
    (([-3, 0, 7, -8],), (1, 2)),
    (([2, 2, 2],), (3, 0)),
    (([10, 20, 30, 40],), (4, 0)),
]


@pytest.mark.parametrize("args, expected", Q20_CASES)
def test_q20_count_pos_neg(args, expected):
    verify(mod.count_pos_neg, args, expected)

Q21_CASES = [
    (([],), 0),
    (([5],), 0),
    (([1, 2, 3, 4, 5],), 1),
    (([-3, 0, 7, -8],), 2),
    (([2, 2, 2],), 0),
    (([10, 20, 30, 40],), 1),
]


@pytest.mark.parametrize("args, expected", Q21_CASES)
def test_q21_count_div_3(args, expected):
    verify(mod.count_div_3, args, expected)

Q22_CASES = [
    (([],), 0),
    (([0],), 1),
    (([1, 2],), 0),
    (([0, 0, 1, 0],), 3),
    (([-1, 0, 1],), 1),
]


@pytest.mark.parametrize("args, expected", Q22_CASES)
def test_q22_count_zeros(args, expected):
    verify(mod.count_zeros, args, expected)

Q23_CASES = [
    (([], 1, 5), 0),
    (([1, 5], 1, 5), 2),
    (([0, 6], 1, 5), 0),
    (([1, 2, 3, 4], 2, 3), 2),
    (([-5, 0, 5], -5, 0), 2),
]


@pytest.mark.parametrize("args, expected", Q23_CASES)
def test_q23_count_in_range(args, expected):
    verify(mod.count_in_range, args, expected)

Q24_CASES = [
    (([], 0), []),
    (([1, 2, 3], 3), []),
    (([1, 2, 3], 0), [1, 2, 3]),
    (([5, 5, 6], 5), [6]),
    (([-3, -1, 0], -2), [-1, 0]),
]


@pytest.mark.parametrize("args, expected", Q24_CASES)
def test_q24_greater_than(args, expected):
    verify(mod.greater_than, args, expected)

Q25_CASES = [
    (([],), None),
    (([5],), 5.0),
    (([1, 2, 3, 4, 5],), 3.0),
    (([-3, 0, 7, -8],), 7.0),
    (([2, 2, 2],), 2.0),
    (([10, 20, 30, 40],), 25.0),
]


@pytest.mark.parametrize("args, expected", Q25_CASES)
def test_q25_positive_average(args, expected):
    verify(mod.positive_average, args, expected)

Q26_CASES = [
    (([],), None),
    ((['a'],), 'a'),
    ((['aa', 'b', 'ccc'],), 'ccc'),
    ((['ab', 'cd'],), 'ab'),
    ((['', 'x'],), 'x'),
]


@pytest.mark.parametrize("args, expected", Q26_CASES)
def test_q26_longest_string(args, expected):
    verify(mod.longest_string, args, expected)

Q27_CASES = [
    (([],), {}),
    (([5],), {5: 1}),
    (([1, 2, 3, 4, 5],), {1: 1, 2: 1, 3: 1, 4: 1, 5: 1}),
    (([-3, 0, 7, -8],), {-3: 1, 0: 1, 7: 1, -8: 1}),
    (([2, 2, 2],), {2: 3}),
    (([10, 20, 30, 40],), {10: 1, 20: 1, 30: 1, 40: 1}),
]


@pytest.mark.parametrize("args, expected", Q27_CASES)
def test_q27_element_frequency(args, expected):
    verify(mod.element_frequency, args, expected)

Q28_CASES = [
    (([],), None),
    (([5],), 5),
    (([1, 2, 3, 4, 5],), 5),
    (([-3, 0, 7, -8],), 7),
    (([2, 2, 2],), 2),
    (([10, 20, 30, 40],), 40),
]


@pytest.mark.parametrize("args, expected", Q28_CASES)
def test_q28_find_largest(args, expected):
    verify(mod.find_largest, args, expected)

Q29_CASES = [
    (([],), None),
    (([5],), 5),
    (([1, 2, 3, 4, 5],), 1),
    (([-3, 0, 7, -8],), -8),
    (([2, 2, 2],), 2),
    (([10, 20, 30, 40],), 10),
]


@pytest.mark.parametrize("args, expected", Q29_CASES)
def test_q29_find_smallest(args, expected):
    verify(mod.find_smallest, args, expected)

Q30_CASES = [
    (([],), None),
    (([5],), None),
    (([5, 5, 5],), None),
    (([1, 2],), 1),
    (([10, 45, 32, 45, 8],), 32),
    (([4, 9, 2, 7, 2, 1],), 7),
    (([-1, -2, -3],), -2),
]


@pytest.mark.parametrize("args, expected", Q30_CASES)
def test_q30_second_largest(args, expected):
    verify(mod.second_largest, args, expected)

Q31_CASES = [
    (([],), None),
    (([5],), None),
    (([5, 5, 5],), None),
    (([1, 2],), 2),
    (([10, 45, 32, 45, 8],), 10),
    (([4, 9, 2, 7, 2, 1],), 2),
    (([-1, -2, -3],), -2),
]


@pytest.mark.parametrize("args, expected", Q31_CASES)
def test_q31_second_smallest(args, expected):
    verify(mod.second_smallest, args, expected)

Q32_CASES = [
    (([5],), 0),
    (([1, 2, 3, 4, 5],), 4),
    (([-3, 0, 7, -8],), 15),
    (([2, 2, 2],), 0),
    (([40, 10, 30, 20],), 30),
    (([-5, -2, -9],), 7),
]


@pytest.mark.parametrize("args, expected", Q32_CASES)
def test_q32_max_min_difference(args, expected):
    verify(mod.max_min_difference, args, expected)

Q33_CASES = [
    (([5],), 0),
    (([1, 2, 3, 4, 5],), 4),
    (([-3, 0, 7, -8],), 2),
    (([2, 2, 2],), 0),
    (([40, 10, 30, 20],), 0),
    (([-5, -2, -9],), 1),
]


@pytest.mark.parametrize("args, expected", Q33_CASES)
def test_q33_largest_index(args, expected):
    verify(mod.largest_index, args, expected)

Q34_CASES = [
    (([],), True),
    (([1],), True),
    (([1, 2, 2, 5, 9],), True),
    (([1, 5, 3],), False),
    (([3, 2, 1],), False),
    (([2, 2],), True),
    (([-5, 0, 5],), True),
    (([5, 1, 4, 1, 3],), False),
]


@pytest.mark.parametrize("args, expected", Q34_CASES)
def test_q34_is_sorted(args, expected):
    verify(mod.is_sorted, args, expected)

Q35_CASES = [
    (([],), []),
    (([1],), [1]),
    (([1, 2, 2, 5, 9],), [1, 2, 2, 5, 9]),
    (([1, 5, 3],), [1, 3, 5]),
    (([3, 2, 1],), [1, 2, 3]),
    (([2, 2],), [2, 2]),
    (([-5, 0, 5],), [-5, 0, 5]),
    (([5, 1, 4, 1, 3],), [1, 1, 3, 4, 5]),
]


@pytest.mark.parametrize("args, expected", Q35_CASES)
def test_q35_bubble_sort(args, expected):
    verify(mod.bubble_sort, args, expected)

Q36_CASES = [
    (([],), []),
    (([1],), [1]),
    (([1, 2, 2, 5, 9],), [9, 5, 2, 2, 1]),
    (([1, 5, 3],), [5, 3, 1]),
    (([3, 2, 1],), [3, 2, 1]),
    (([2, 2],), [2, 2]),
    (([-5, 0, 5],), [5, 0, -5]),
    (([5, 1, 4, 1, 3],), [5, 4, 3, 1, 1]),
]


@pytest.mark.parametrize("args, expected", Q36_CASES)
def test_q36_selection_sort_desc(args, expected):
    verify(mod.selection_sort_desc, args, expected)

Q37_CASES = [
    (([],), []),
    (([5],), [5]),
    (([1, 2, 3, 4, 5],), [5, 4, 3, 2, 1]),
    (([-3, 0, 7, -8],), [-8, 7, 0, -3]),
    (([2, 2, 2],), [2, 2, 2]),
    (([10, 20, 30, 40],), [40, 30, 20, 10]),
]


@pytest.mark.parametrize("args, expected", Q37_CASES)
def test_q37_reverse_slice(args, expected):
    verify(mod.reverse_slice, args, expected)

Q38_CASES = [
    (([],), []),
    (([5],), [5]),
    (([1, 2, 3, 4, 5],), [5, 4, 3, 2, 1]),
    (([-3, 0, 7, -8],), [-8, 7, 0, -3]),
    (([2, 2, 2],), [2, 2, 2]),
    (([10, 20, 30, 40],), [40, 30, 20, 10]),
]


@pytest.mark.parametrize("args, expected", Q38_CASES)
def test_q38_reverse_swap(args, expected):
    verify(mod.reverse_swap, args, expected)

Q39_CASES = [
    (([],), []),
    (([5],), [5]),
    (([1, 2, 3, 4, 5],), [5, 2, 3, 4, 1]),
    (([-3, 0, 7, -8],), [-8, 0, 7, -3]),
    (([2, 2, 2],), [2, 2, 2]),
    (([10, 20, 30, 40],), [40, 20, 30, 10]),
]


@pytest.mark.parametrize("args, expected", Q39_CASES)
def test_q39_swap_first_last(args, expected):
    verify(mod.swap_first_last, args, expected)

Q40_CASES = [
    (([],), []),
    (([5],), [5]),
    (([1, 2, 3, 4, 5],), [2, 3, 4, 5, 1]),
    (([-3, 0, 7, -8],), [0, 7, -8, -3]),
    (([2, 2, 2],), [2, 2, 2]),
    (([10, 20, 30, 40],), [20, 30, 40, 10]),
]


@pytest.mark.parametrize("args, expected", Q40_CASES)
def test_q40_rotate_left_once(args, expected):
    verify(mod.rotate_left_once, args, expected)

Q41_CASES = [
    (([],), []),
    (([5],), [5]),
    (([1, 2, 3, 4, 5],), [5, 1, 2, 3, 4]),
    (([-3, 0, 7, -8],), [-8, -3, 0, 7]),
    (([2, 2, 2],), [2, 2, 2]),
    (([10, 20, 30, 40],), [40, 10, 20, 30]),
]


@pytest.mark.parametrize("args, expected", Q41_CASES)
def test_q41_rotate_right_once(args, expected):
    verify(mod.rotate_right_once, args, expected)

Q42_CASES = [
    (([], 3), []),
    (([1], 5), [1]),
    (([1, 2, 3, 4, 5], 0), [1, 2, 3, 4, 5]),
    (([1, 2, 3, 4, 5], 2), [3, 4, 5, 1, 2]),
    (([1, 2, 3, 4, 5], 5), [1, 2, 3, 4, 5]),
    (([1, 2, 3, 4, 5], 7), [3, 4, 5, 1, 2]),
]


@pytest.mark.parametrize("args, expected", Q42_CASES)
def test_q42_rotate_left(args, expected):
    verify(mod.rotate_left, args, expected)

Q43_CASES = [
    (([], 3), []),
    (([1], 5), [1]),
    (([1, 2, 3, 4, 5], 0), [1, 2, 3, 4, 5]),
    (([1, 2, 3, 4, 5], 2), [4, 5, 1, 2, 3]),
    (([1, 2, 3, 4, 5], 5), [1, 2, 3, 4, 5]),
    (([1, 2, 3, 4, 5], 7), [4, 5, 1, 2, 3]),
]


@pytest.mark.parametrize("args, expected", Q43_CASES)
def test_q43_rotate_right(args, expected):
    verify(mod.rotate_right, args, expected)

Q44_CASES = [
    (([], []), True),
    (([1], [1]), True),
    (([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), True),
    (([1, 2, 3, 4, 5], [3, 5, 4, 1, 2]), False),
    (([1, 2], [1, 2, 1]), False),
    (([1, 1, 2], [1, 2, 1]), True),
]


@pytest.mark.parametrize("args, expected", Q44_CASES)
def test_q44_is_list_rotation(args, expected):
    verify(mod.is_list_rotation, args, expected)

Q45_CASES = [
    (([],), []),
    (([0],), [0]),
    (([1, 2],), [1, 2]),
    (([0, 0],), [0, 0]),
    (([0, 1, 0, 3, 12],), [1, 3, 12, 0, 0]),
    (([4, 5, 0, 1, 9, 0, 5, 0],), [4, 5, 1, 9, 5, 0, 0, 0]),
]


@pytest.mark.parametrize("args, expected", Q45_CASES)
def test_q45_move_zeros(args, expected):
    verify(mod.move_zeros, args, expected)

Q46_CASES = [
    (([],), ([], [])),
    (([5],), ([], [5])),
    (([1, 2, 3, 4, 5],), ([2, 4], [1, 3, 5])),
    (([-3, 0, 7, -8],), ([0, -8], [-3, 7])),
    (([2, 2, 2],), ([2, 2, 2], [])),
    (([10, 20, 30, 40],), ([10, 20, 30, 40], [])),
]


@pytest.mark.parametrize("args, expected", Q46_CASES)
def test_q46_split_even_odd(args, expected):
    verify(mod.split_even_odd, args, expected)

Q47_CASES = [
    (([],), []),
    (([5],), [5]),
    (([1, 2, 3, 4, 5],), [1, 2, 3, 4, 5]),
    (([-3, 0, 7, -8],), [0, 0, 7, 0]),
    (([2, 2, 2],), [2, 2, 2]),
    (([10, 20, 30, 40],), [10, 20, 30, 40]),
]


@pytest.mark.parametrize("args, expected", Q47_CASES)
def test_q47_zero_negatives(args, expected):
    verify(mod.zero_negatives, args, expected)

Q48_CASES = [
    (([], 1), []),
    (([5], 5), []),
    (([1, 2, 3, 2], 2), [1, 3]),
    (([1, 2, 3], 4), [1, 2, 3]),
    (([-1, 0, -1], -1), [0]),
    (([0, 0, 0], 0), []),
]


@pytest.mark.parametrize("args, expected", Q48_CASES)
def test_q48_remove_all(args, expected):
    verify(mod.remove_all, args, expected)

Q49_CASES = [
    (([],), []),
    (([1],), [1]),
    (([1, 1, 1],), [1]),
    (([1, 2, 3],), [1, 2, 3]),
    (([1, 2, 2, 3, 1, 4, 3],), [1, 2, 3, 4]),
    (([1, 2, 2, 3, 1, 4, 3, 3],), [1, 2, 3, 4]),
]


@pytest.mark.parametrize("args, expected", Q49_CASES)
def test_q49_dedupe(args, expected):
    verify(mod.dedupe, args, expected)

Q50_CASES = [
    (([],), []),
    (([1],), []),
    (([1, 1, 1],), [1]),
    (([1, 2, 3],), []),
    (([1, 2, 2, 3, 1, 4, 3],), [2, 1, 3]),
    (([1, 2, 2, 3, 1, 4, 3, 3],), [2, 1, 3]),
]


@pytest.mark.parametrize("args, expected", Q50_CASES)
def test_q50_duplicated(args, expected):
    verify(mod.duplicated, args, expected)

Q51_CASES = [
    (([], []), []),
    (([1], []), []),
    (([1, 2], [3, 4]), []),
    (([1, 1], [1]), [1]),
    (([1, 2, 3, 4, 5, 2], [4, 5, 6, 2, 7]), [2, 4, 5]),
]


@pytest.mark.parametrize("args, expected", Q51_CASES)
def test_q51_common_elements(args, expected):
    verify(mod.common_elements, args, expected)

Q52_CASES = [
    (([],), True),
    (([1],), True),
    (([1, 1, 1],), True),
    (([1, 2, 3],), False),
    (([1, 2, 2, 3, 1, 4, 3],), False),
    (([1, 2, 2, 3, 1, 4, 3, 3],), False),
]


@pytest.mark.parametrize("args, expected", Q52_CASES)
def test_q52_all_same(args, expected):
    verify(mod.all_same, args, expected)

Q53_CASES = [
    (([],), True),
    (([1],), True),
    (([1, 1],), True),
    (([1, 2],), False),
    (([1, 2, 1],), True),
    (([1, 2, 2, 1],), True),
    (([1, 2, 3],), False),
]


@pytest.mark.parametrize("args, expected", Q53_CASES)
def test_q53_is_list_palindrome(args, expected):
    verify(mod.is_list_palindrome, args, expected)

Q54_CASES = [
    (([],), 1),
    (([1],), 2),
    (([2],), 1),
    (([1, 2, 4, 5, 6],), 3),
    (([3, 1, 2, 5],), 4),
]


@pytest.mark.parametrize("args, expected", Q54_CASES)
def test_q54_missing_number(args, expected):
    verify(mod.missing_number, args, expected)

Q55_CASES = [
    (([],), []),
    (([5],), []),
    (([1, 2, 3],), []),
    (([3, 7, 5, 9, 4],), [6, 8]),
    (([-2, 2],), [-1, 0, 1]),
]


@pytest.mark.parametrize("args, expected", Q55_CASES)
def test_q55_missing_numbers(args, expected):
    verify(mod.missing_numbers, args, expected)

Q56_CASES = [
    (([], 5), []),
    (([5], 5), []),
    (([1, 4, 2, 3], 5), [(1, 4), (2, 3)]),
    (([2, 2, 2], 4), [(2, 2)]),
    (([1, 2, 3], 10), []),
    (([-1, 6, 0, 5], 5), [(-1, 6), (0, 5)]),
]


@pytest.mark.parametrize("args, expected", Q56_CASES)
def test_q56_pairs_with_sum(args, expected):
    verify(mod.pairs_with_sum, args, expected)
