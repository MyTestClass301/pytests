import pytest


@pytest.fixture
def user():
    print("Создаём пользователя")
    return {"name": "Ivan"}


def test_1(user):
    assert user["name"] == "Ivan"


def test_2(user):
    assert user["name"] == "Ivan"


# pytest -sv scope_function_test.py
