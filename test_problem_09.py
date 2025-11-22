import pytest
from problem_09 import f


@pytest.mark.parametrize(
    "prices,expected",
    [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
        ([10, 1, 5, 6, 7, 1], 6)
    ],
)
def test_problem_09(prices, expected):
    assert f(prices) == expected