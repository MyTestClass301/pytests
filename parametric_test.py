import pytest


@pytest.mark.parametrize("a,b,result", [
    (1, 2, 3),
    (2, 2, 4)
])
def test_sum(a, b, result):
    assert a + b == result
