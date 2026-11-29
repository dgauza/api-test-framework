
from http import HTTPStatus
from time import perf_counter

import pytest
import requests

BASE_URL = "https://httpbin.org"


def test_measure_response_time():
    # Arrange
    url = f"{BASE_URL}/get"

    # Act
    start_time = perf_counter()

    response = requests.get(
        url,
        timeout=(3, 5)
    )

    total_time = perf_counter() - start_time
    response_time = response.elapsed.total_seconds()

    # Diagnostics
    print(f"\nResponse time: {response_time * 1000:.2f} ms")
    print(f"Total time: {total_time * 1000:.2f} ms")

    # Assert
    assert response.status_code == HTTPStatus.OK


@pytest.mark.skip(
    reason="Read timeout requires a controlled test environment"
)
def test_read_timeout():
    # Arrange
    url = f"{BASE_URL}/delay/3"
    timeout = (3, 1)

    # Act & Assert
    with pytest.raises(requests.exceptions.ReadTimeout):
        requests.get(
            url,
            timeout=timeout
        )
