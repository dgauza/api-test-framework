import pytest


@pytest.fixture(scope="module")
def mutable_user() -> dict[str, str]:
    print("\nFIXTURE: Creating new user")

    return {
        "name": "John Smith",
        "email": "john@example.com"
    }


def test_modify_user_name(mutable_user: dict[str, str]) -> None:
    mutable_user["name"] = "Alice"

    print(f"Modified user: {mutable_user}")

    assert mutable_user["name"] == "Alice"


def test_original_user_name(mutable_user: dict[str, str]) -> None:
    print(f"Current user: {mutable_user}")

    assert mutable_user["name"] == "John Smith"
