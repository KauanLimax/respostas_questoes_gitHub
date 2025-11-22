import pytest
from problem_10 import f


@pytest.mark.parametrize(
    "nums,expected",
    [
        ([1, 2, 3, 3], True),
        ([1, 2, 3, 4], False),
    ],
)
def test_problem_10(nums, expected):
    assert f(nums) == expected