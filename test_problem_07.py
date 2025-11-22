import pytest
from problem_07 import f


@pytest.mark.parametrize(
    "x,y,a,b",
    [
        ([-2, -2, -1, -1, 0, 0, 1, 1, 2, 2], [0, 0, 2, 3, 4, 4, 5, 6, 8, 8], 4.0, 1.9),
    ],
)
def test_problem_07(x, y, a, b):
    output = f(x, y)
    assert output[0] == pytest.approx(a, .1)
    assert output[1] == pytest.approx(b, .1)
