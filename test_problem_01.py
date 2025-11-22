import pytest
from problem_01 import f


@pytest.mark.parametrize(
    "nums,alvo,expected",
    [
        ([2, 7, 11, 15], 9, (0, 1)),
        ([3, 2, 4], 6, (1, 2)),
        ([3, 3], 6, (0, 1))
    ],
)
def test_problem_01(nums, alvo, expected):
    assert f(nums, alvo) == expected
