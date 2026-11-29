from email.headerregistry import ContentTypeHeader
from http import HTTPStatus
from urllib.parse import urlparse, parse_qs

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_analyze_http_headers():
    # Arrange
    headers = {
        "Accept": "application/json",
        "User-Agent": "API-Test-Framework/0.1.0"
    }

    # Act
    response = requests.get(
        f"{BASE_URL}/users/1",
        headers=headers,
        timeout=5
    )

    # Diagnostics
    print("\nREQUEST HEADERS:")

    for key, value in response.request.headers.items():
        print(f"{key}: {value}")

    print("\nRESPONSE HEADERS:")

    for key, value in response.headers.items():
        print(f"{key}: {value}")

    # Assert
    assert response.status_code == 200



from http import HTTPStatus

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_user_content_type():
    # Arrange
    headers = {
        "Accept": "application/json",
        "User-Agent": "API-Test-Framework/0.1.0"
    }

    # Act
    response = requests.get(
        f"{BASE_URL}/users/1",
        headers=headers,
        timeout=5
    )

    # Assert
    assert response.status_code == HTTPStatus.OK
    assert "Content-Type" in response.headers

    content_type = response.headers["Content-Type"]
    media_type = content_type.split(";")[0].strip().lower()

    assert media_type == "application/json"
    assert isinstance(response.json(), dict)

def experiment_content_negotiation():
    # Arrange
    headers = {
        "Accept": "application/xml;q=1.0, application/json;q=0.5"
    }

    # Act
    response = requests.get(
        f"{BASE_URL}/users/1",
        headers=headers,
        timeout=5
    )

    # Diagnostics
    print(f"\nRequested format: {headers['Accept']}")
    print(f"Status code: {response.status_code}")
    print(f"Content-Type: {response.headers.get('Content-Type')}")
    print(f"Response body: {response.text}")




def experiment_url_encoding():
    # Arrange
    username = "John & Smith"

    # Act
    request = requests.Request(
        method="GET",
        url=f"{BASE_URL}/users",
        params={"username": username}
    )

    prepared_request = request.prepare()

    parsed_url = urlparse(prepared_request.url)
    query_parameters = parse_qs(
        parsed_url.query,
        keep_blank_values=True
    )

    # Diagnostics
    print(f"\nPrepared URL: {prepared_request.url}")
    print(f"Parsed parameters: {query_parameters}")

    # Assert
    assert parsed_url.scheme == "https"
    assert parsed_url.netloc == "jsonplaceholder.typicode.com"
    assert parsed_url.path == "/users"
    assert query_parameters == {"username": [username]}
    assert parsed_url.fragment == ""
