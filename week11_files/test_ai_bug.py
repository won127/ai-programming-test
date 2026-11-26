import pytest

from bug3_logic import find_max


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([95, 85, 70, 60], 95),  # Maximum is the first element.
        ([70, 85, 60, 95], 95),  # Maximum is the last element.
        ([10, 20, 30], 30),  # Maximum is the last element in a short list.
        ([5], 5),  # A single-element list.
        ([-5, -2, -9], -2),  # All values are negative.
        ([3, 3, 3], 3),  # All values are equal.
    ],
)
def test_find_max_returns_largest_score(scores, expected):
    assert find_max(scores) == expected


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([1, 2], 2),  # Two-element list; maximum is at the end.
        ([2, 1], 2),  # Two-element list; maximum is at the beginning.
    ],
)
def test_find_max_with_two_scores(scores, expected):
    assert find_max(scores) == expected


def test_find_max_raises_index_error_for_empty_list():
    with pytest.raises(IndexError):
        find_max([])