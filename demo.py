import pytest


@pytest.fixture(scope="session")
def session_fix():
    print("SESSION")


@pytest.fixture(scope="module")
def module_fix():
    print("MODULE")


@pytest.fixture(scope="function")
def function_fix():
    print("FUNCTION")
