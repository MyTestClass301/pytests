import pytest


@pytest.fixture
def user():
    return {"name": "Ivan"}


def test_user(user):
    assert user["name"] == "Ivan"
