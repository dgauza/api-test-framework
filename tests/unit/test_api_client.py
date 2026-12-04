from http import HTTPStatus
from unittest.mock import Mock

import pytest
import requests

from api_test_framework.api_client import APIClient


@pytest.mark.regression
def test_get_request():
    # Arrange
    session = Mock(spec=requests.Session)

    expected_response = Mock(spec=requests.Response)
    expected_response.status_code = HTTPStatus.OK

    session.request.return_value = expected_response

    api_client = APIClient(
        session=session,
        base_url="https://example.com",
        timeout=5.0
    )

    # Act
    response = api_client.get("/users/1")

    # Assert
    session.request.assert_called_once_with(
        "GET",
        "https://example.com/users/1",
        timeout=5.0
    )

    assert response is expected_response

@pytest.mark.regression
def test_post_request_with_custom_timeout():
    # Arrange
    session = Mock(spec=requests.Session)

    expected_response = Mock(spec=requests.Response)
    expected_response.status_code = HTTPStatus.CREATED

    session.request.return_value = expected_response

    api_client = APIClient(
        session=session,
        base_url="https://example.com",
        timeout=5.0
    )

    payload = {
        "name": "John Smith"
    }

    # Act
    response = api_client.post(
        "/users",
        json=payload,
        timeout=15.0
    )

    # Assert
    session.request.assert_called_once_with(
        "POST",
        "https://example.com/users",
        json=payload,
        timeout=15.0
    )

    assert response is expected_response


@pytest.mark.regression
def test_request_timeout(caplog):
    # Arrange
    session = Mock(spec=requests.Session)

    expected_error = requests.exceptions.Timeout(
        "Simulated timeout"
    )

    session.request.side_effect = expected_error

    api_client = APIClient(
        session=session,
        base_url="https://example.com",
        timeout=5.0
    )

    # Act & Assert
    with pytest.raises(requests.exceptions.Timeout) as exc_info:
        api_client.get("/users/1")

    assert exc_info.value is expected_error

    session.request.assert_called_once_with(
        "GET",
        "https://example.com/users/1",
        timeout=5.0
    )

    assert "Error: Timeout" in caplog.text

@pytest.mark.regression
@pytest.mark.parametrize(
    "client_method, expected_method",
    [
        ("put", "PUT"),
        ("patch", "PATCH"),
        ("delete", "DELETE")
    ]
)
def test_http_method_delegation(
        client_method, expected_method
):
    # Arrange
    session = Mock(spec=requests.Session)

    expected_response = Mock(spec=requests.Response)
    expected_response.status_code = HTTPStatus.OK

    session.request.return_value = expected_response

    api_client = APIClient(
        session=session,
        base_url="https://example.com/",
        timeout=5.0
    )

    # Act
    method = getattr(api_client, client_method)
    response = method("/users/1")

    # Assert
    session.request.assert_called_once_with(
        expected_method,
        "https://example.com/users/1",
        timeout=5.0
    )

    assert response is expected_response

@pytest.mark.regression
@pytest.mark.parametrize(
    "request_kwargs",
    [
        {"auth": ("test-user", "test-password")},
        {"headers": {"X-API-Key": "test-key"}},
        {"headers": {"Authorization": "Bearer test-token"}},
    ],
    ids=["basic_auth", "api_key", "bearer"],
)
def test_api_client_forwards_auth_arguments(request_kwargs):
    session = Mock(spec=requests.Session)
    response = Mock(spec=requests.Response)
    response.status_code = HTTPStatus.OK
    session.request.return_value = response

    client = APIClient(
        session=session,
        base_url="https://api.example.com",
        timeout=5.0,
    )

    client.get(
        "/users/1",**request_kwargs,
    )

    session.request.assert_called_once_with(
        "GET",
        "https://api.example.com/users/1", **request_kwargs,
        timeout=5.0,
    )