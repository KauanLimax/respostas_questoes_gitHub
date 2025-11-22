import pytest
from problem_05 import f


@pytest.mark.parametrize(
    "x,y,expected",
    [
        ([1, 2, 3, 4], [5, 6, 7, 8], [1, 5, 2, 6, 3, 7, 4, 8]),
        ([3, 2, 4], ["a", "b", "c"], [3, "a", 2, "b", 4, "c"]),
        ([0, "a", 3], [1, 3, "c"], [0, 1, "a", 3, 3, "c"]),
        ([1], [2], [1, 2])
    ],
)
def test_problem_05(x, y, expected):
    assert f(x, y) == expected
