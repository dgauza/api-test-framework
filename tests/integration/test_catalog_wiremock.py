import os
from http import HTTPStatus

import pytest

from api_test_framework.api_client import APIClient

@pytest.mark.regression
@pytest.mark.parametrize(
    "path, expected_status, expected_body",
    [
        pytest.param(
            "/catalog/items/42",
            HTTPStatus.OK,
            {"id": 42, "name": "Keyboard"},
            id="catalog_ok",
        ),
        pytest.param(
            "/catalog/items/43",
            HTTPStatus.SERVICE_UNAVAILABLE,
            {"error": "catalog unavailable"},
            id="catalog_error")
    ],
)
def test_catalog_response(http_session, api_timeout, path, expected_status, expected_body):
    #Arrange
    base_url = os.getenv("WIREMOCK_BASE_URL")
    if not base_url:
        pytest.skip("Set WIREMOCK_BASE_URL to run this test")

    #Act
    client = APIClient(session=http_session, base_url=base_url, timeout=api_timeout)

    response = client.get(endpoint=path)

    #Assert
    assert response.status_code == expected_status
    assert response.json() == expected_body
