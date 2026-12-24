"""Tests for section 30: Final Mastery Test (no notes, aim for 90 minutes)."""
import pytest

from helpers import load, verify

mod = load("s30_final_mastery_test")

Q3_CASES = [
    (('', 2), []),
    (('a', 1), ['a']),
    (('The cat. The dog! the end', 1), ['the']),
    (('b a a b c', 2), ['b', 'a']),
    (('Hi, hi; bye', 5), ['hi', 'bye']),
]


@pytest.mark.parametrize("args, expected", Q3_CASES)
def test_q03_top_words(args, expected):
    verify(mod.top_words, args, expected)

Q4_CASES = [
    (('',), ''),
    (('a',), 'a1'),
    (('aaab',), 'a3b1'),
    (('aaaaaaaaaaaab',), 'a12b1'),
    (('aabaa',), 'a2b1a2'),
]


@pytest.mark.parametrize("args, expected", Q4_CASES)
def test_q04_rle_encode(args, expected):
    verify(mod.rle_encode, args, expected)

Q5_CASES = [
    (([],), []),
    (([5],), [1]),
    (([1, 2, 3, 4],), [24, 12, 8, 6]),
    (([0, 4, 5],), [20, 0, 0]),
    (([0, 0, 2],), [0, 0, 0]),
    (([-1, 2, -3],), [-6, 3, -2]),
]


@pytest.mark.parametrize("args, expected", Q5_CASES)
def test_q05_product_except_self(args, expected):
    verify(mod.product_except_self, args, expected)

Q6_CASES = [
    (([],), 0),
    (([1],), 1),
    (([1, 1, 1],), 1),
    (([1, 3, 5],), 1),
    (([-1, 0, 1],), 3),
    (([100, 4, 200, 1, 3, 2],), 4),
]


@pytest.mark.parametrize("args, expected", Q6_CASES)
def test_q06_longest_consecutive(args, expected):
    verify(mod.longest_consecutive, args, expected)
