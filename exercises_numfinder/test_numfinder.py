import pytest

from numfinder import NumFinder


@pytest.mark.parametrize("nums,expected", [
    ([5, 2, 10, 3], (2, 10)),
    ([4, 25, 7, 9], (4, 25)),
    ([4, 3, 2, 1], (1, 4)),
    ([1, 2, 3, 4], (1, 4)),   # failed with the old elif version
    ([7], (7, 7)),
])
def test_find_smallest_and_largest(nums, expected):
    assert NumFinder().find(nums) == expected


def test_second_call_does_not_keep_old_values():
    finder = NumFinder()
    finder.find([1, 100])
    assert finder.find([5, 6]) == (5, 6)
