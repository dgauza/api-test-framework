import os

import pytest
import requests
import json

from api_test_framework.api_client import APIClient
from pathlib import Path


def pytest_addoption(parser):
    parser.addoption(
        "--api-base-url",
        action="store",
        default=os.getenv(
            "API_BASE_URL",
            "https://jsonplaceholder.typicode.com"
        ),
        help="Base URL of the tested API"
    )

    parser.addoption(
        "--api-timeout",
        action="store",
        type=float,
        default=5.0,
        help="Default HTTP request timeout in seconds"
    )

@pytest.fixture(scope="session")
def api_timeout(pytestconfig):
    return pytestconfig.getoption("--api-timeout")

@pytest.fixture(scope="session")
def base_url(pytestconfig):
    return pytestconfig.getoption("--api-base-url")


@pytest.fixture(scope="function")
def http_session():
    with requests.Session() as session:
        yield session

@pytest.fixture(scope="function")
def api_client(http_session, base_url, api_timeout):
    return APIClient(
        session=http_session,
        base_url=base_url,
        timeout=api_timeout
    )

@pytest.fixture(scope="function")
def create_user_payload():
    file_path = (
            Path(__file__).resolve().parent
            / "data"
            / "create_user.json"
    )

    with file_path.open(encoding="utf-8") as file:
        return json.load(file)

@pytest.fixture(scope="function")
def user_payload_factory(faker):
    def build(**overrides):
        payload = {
            "name": faker.name(),
            "username": faker.user_name(),
            "email": faker.email(),
        }
        return {**payload, **overrides}
    return build

@pytest.fixture(scope="session")
def create_user_response_schema():
    file_path = (
            Path(__file__).resolve().parent
            / "schemas"
            / "create_user_response.json"
    )

    with file_path.open(encoding="utf-8") as file:
        return json.load(file)