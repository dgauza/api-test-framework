import pytest


@pytest.fixture
def user_data() -> dict[str, str]:
    print("\nFIXTURE: Preparing shared user data")

    return {
        "name": "John Smith",
        "email": "john@example.com"
    }
