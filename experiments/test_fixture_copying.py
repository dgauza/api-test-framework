import pytest


@pytest.fixture(scope="module")
def original_user():
    print("\nCreating original user")

    return {
        "id": 1,
        "name": "John"
    }


@pytest.fixture(scope="function")
def copied_user(original_user):
    print("\nCreating user copy")

    return original_user.copy()

def test_modify_copied_user(copied_user, original_user):
    assert copied_user is not original_user

    copied_user["name"] = "Alice"

    assert copied_user["name"] == "Alice"
    assert original_user["name"] == "John"


def test_copied_user_preserves_initial_state(copied_user):
    assert copied_user["name"] == "John"