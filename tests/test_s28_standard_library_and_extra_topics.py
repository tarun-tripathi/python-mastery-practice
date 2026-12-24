"""Tests for section 28: Standard Library and Extra Topics."""
import pytest

from helpers import load, verify

mod = load("s28_standard_library_and_extra_topics")

Q3_CASES = [
    (('2026-12-22', '2026-12-22'), 0),
    (('2026-12-21', '2026-12-22'), 1),
    (('2024-02-28', '2024-03-01'), 2),
    (('2025-02-28', '2025-03-01'), 1),
    (('2000-01-01', '2026-01-01'), 9497),
]


@pytest.mark.parametrize("args, expected", Q3_CASES)
def test_q03_age_in_days(args, expected):
    verify(mod.age_in_days, args, expected)

Q4_CASES = [
    (('',), False),
    (('12345',), False),
    (('987654321',), False),
    (('9876543210',), True),
    (('98765432101',), False),
    (('98765 4321',), False),
    (('abcdefghij',), False),
]


@pytest.mark.parametrize("args, expected", Q4_CASES)
def test_q04_valid_phone(args, expected):
    verify(mod.valid_phone, args, expected)

Q5_CASES = [
    (('',), []),
    (('no numbers',), []),
    (('7',), [7]),
    (('a10b200',), [10, 200]),
    (('3 cats and 14 dogs',), [3, 14]),
]


@pytest.mark.parametrize("args, expected", Q5_CASES)
def test_q05_extract_numbers(args, expected):
    verify(mod.extract_numbers, args, expected)
