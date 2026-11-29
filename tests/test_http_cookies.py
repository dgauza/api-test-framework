
from http import HTTPStatus

import requests

BASE_URL = "https://httpbin.org"


def test_send_cookie():
    # Arrange
    cookies = {
        "language": "pl",
        "theme": "dark"
    }

    # Act
    response = requests.get(
        f"{BASE_URL}/cookies",
        cookies=cookies,
        timeout=5
    )

    # Diagnostics
    print(f"\nCookie header: {response.request.headers.get('Cookie')}")
    print(f"Response body: {response.json()}")

    # Assert
    assert response.status_code == HTTPStatus.OK
    assert response.json()["cookies"] == cookies


def test_cookies_are_not_preserved_between_independent_requests():
    # Arrange
    cookies = {
        "language": "pl",
        "theme": "dark"
    }

    # Act
    cookies_get_response = requests.get(
        f"{BASE_URL}/cookies",
        cookies=cookies,
        timeout=5
    )


    # Assert
    assert cookies_get_response.status_code == HTTPStatus.OK
    assert cookies_get_response.json()["cookies"] == cookies

    # Act
    second_get_response = requests.get(
        f"{BASE_URL}/cookies",
        timeout=5
    )

    # Assert
    assert second_get_response.status_code == HTTPStatus.OK
    assert second_get_response.json()["cookies"] == {}


def test_cookies_preserved_in_session():
    # Arrange
    cookies = {
        "language": "pl",
        "theme": "dark"
    }

    url = f"{BASE_URL}/cookies"

    with requests.Session() as session:
        session.cookies.update(cookies)

        # Act
        first_response = session.get(url, timeout=5)
        second_response = session.get(url, timeout=5)

        # Assert
        assert first_response.status_code == HTTPStatus.OK
        assert second_response.status_code == HTTPStatus.OK

        assert first_response.json()["cookies"] == cookies
        assert second_response.json()["cookies"] == cookies



def test_server_cookies_preserved_in_session():
    # Arrange
    cookies = {
        "language": "pl",
        "theme": "dark"
    }

    with requests.Session() as session:

        # Act - obtain cookies from the server
        set_response = session.get(
            f"{BASE_URL}/cookies/set",
            params=cookies,
            allow_redirects=False,
            timeout=5
        )

        # Assert
        assert set_response.status_code == HTTPStatus.FOUND
        assert "Set-Cookie" in set_response.headers
        assert set_response.cookies.get_dict() == cookies
        assert session.cookies.get_dict() == cookies

        # Act - reuse the session
        get_response = session.get(
            f"{BASE_URL}/cookies",
            allow_redirects=False,
            timeout=5
        )

        # Assert
        assert get_response.status_code == HTTPStatus.OK
        assert get_response.json()["cookies"] == cookies

