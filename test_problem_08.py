import pytest
from problem_08 import f


@pytest.mark.parametrize(
    "nums,expected",
    [
        ([1, 2, 4, 6], [48, 24, 12, 8]),
        ([-1, 0, 1, 2, 3], [0, -6, 0, 0, 0])
    ],
)
def test_problem_08(nums, expected):
    assert f(nums) == expected