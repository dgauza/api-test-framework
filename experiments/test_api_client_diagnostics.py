import pytest
import requests

from api_test_framework.api_client import APIClient


def test_api_client_timeout(monkeypatch, caplog):

    def simulate_timeout(*args, **kwargs):
        raise requests.exceptions.Timeout(
            "Simulated timeout"
        )

    with requests.Session() as session:

        monkeypatch.setattr(
            session,
            "request",
            simulate_timeout
        )

        api_client = APIClient(
            session=session,
            base_url="https://example.com",
            timeout=5.0
        )

        with pytest.raises(requests.exceptions.Timeout):
            api_client.get("/users/1")

    assert "Error: Timeout" in caplog.text