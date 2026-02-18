import pytest


@pytest.fixture(scope="class")
def db_connection():
    print("Подключение к БД")
    return "connection"


class TestUsers:

    def test_1(self, db_connection):
        pass

    def test_2(self, db_connection):
        pass


# pytest -sv scope_class_test.py
