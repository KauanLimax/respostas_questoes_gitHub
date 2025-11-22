import pytest
from problem_04 import f


@pytest.mark.parametrize(
    "lista,expected",
    [
        ([8, 3, 56, 101], 2),
        ([96, 1013, 76, 45, 92, 7, 345, 66, 2], 5),
        ([2, 4, 67, 8, 10, 12, 14, 16, 18, 20], 9),
        ([3, 9, 15, 21, 89, 999, 107, 76], 1)
    ],
)
def test_problem_04(lista, expected):
    assert f(lista) == expected