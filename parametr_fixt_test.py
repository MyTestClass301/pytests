import pytest


@pytest.fixture
def base_url():
    return "https://api.test.com"


@pytest.mark.parametrize("endpoint", [
    "/users",
    "/orders"
])
def test_api(base_url, endpoint):
    assert base_url == endpoint
