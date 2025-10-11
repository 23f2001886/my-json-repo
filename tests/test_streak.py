import pytest
from streak import longest_positive_streak

def test_empty_list():
    assert longest_positive_streak([]) == 0

def test_longest_streak_wins():
    assert longest_positive_streak([2, 3, -1, 5, 6, 7, 0, 4]) == 3

def test_all_positive():
    assert longest_positive_streak([1, 1, 1]) == 3

def test_all_non_positive():
    assert longest_positive_streak([-1, -2, -3, 0]) == 0

def test_streak_at_end():
    assert longest_positive_streak([1, 2, -5, 4, 5, 6]) == 3

def test_streak_at_beginning():
    assert longest_positive_streak([4, 5, 6, -5, 1, 2]) == 3

def test_single_positive():
    assert longest_positive_streak([5]) == 1

def test_single_negative():
    assert longest_positive_streak([-5]) == 0

def test_zeros_break_streak():
    assert longest_positive_streak([1, 2, 0, 3, 4, 5]) == 3

def test_mixed_numbers():
    assert longest_positive_streak([-2, 1, 3, -4, 5, 6, 7, 8, 0, 9]) == 4