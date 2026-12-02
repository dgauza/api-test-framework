import pytest
import requests


@pytest.fixture(scope="function")
def http_session():
    print("\nSETUP: Creating HTTP session")

    session = requests.Session()

    yield session

    session.close()

    print("\nTEARDOWN: Closing HTTP session")


def test_get_user(http_session):
    response = http_session.get(
        "https://jsonplaceholder.typicode.com/users/1",
        timeout=5
    )

    assert response.status_code == 200
    assert response.json()["id"] == 1