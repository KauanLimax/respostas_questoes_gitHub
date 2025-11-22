import pytest
from problem_02 import f


@pytest.mark.parametrize(
    "nums,expected",
    [
        ([1, 2, 2, 4], (2, 3)),
        ([1, 1], (1, 2))
    ],
)
def test_problem_02(nums, expected):
    assert f(nums) == expected
