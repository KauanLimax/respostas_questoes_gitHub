import pytest
from problem_03 import f


@pytest.mark.parametrize(
    "lista,busca,expected",
    [
        ([(18, 'Ana'), (10, 'Bruno'), (15, 'Carlos'), (3, 'Daniela')],
         15, "Carlos"),
        ([(187, 'Isabela'), (13, 'João'), (199, 'Karen'), (201, 'Leonardo')],
         199, "Karen"),
    ],
)
def test_problem_03(lista, busca, expected):
    assert f(lista, busca) == expected
