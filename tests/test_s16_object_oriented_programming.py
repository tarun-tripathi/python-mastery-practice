"""Tests for section 16: Object-Oriented Programming."""
import pytest

from helpers import load, verify

mod = load("s16_object_oriented_programming")

Q8_CASES = [
    ((0, 5), 0),
    ((5, 2), 10),
    ((-3, 3), -9),
    ((7, 0), 0),
]


@pytest.mark.parametrize("args, expected", Q8_CASES)
def test_q08_Calc(args, expected):
    verify(lambda a, b: mod.Calc().add(a).mul(b).value, args, expected)
