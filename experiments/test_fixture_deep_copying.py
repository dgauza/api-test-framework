import copy

import pytest


@pytest.fixture(scope="module")
def original_user():
    print("\nCreating original user")

    return {
        "id": 1,
        "name": "John",
        "address": {
            "city": "Warsaw",
            "country": "Poland"
        }
    }


@pytest.fixture(scope="function")
def copied_user(original_user):
    print("\nCreating user copy")

    return copy.deepcopy(original_user)

def test_modify_nested_user_data(copied_user, original_user):
    assert copied_user is not original_user

    copied_user["address"]["city"] = "Berlin"

    assert copied_user["address"]["city"] == "Berlin"
    assert original_user["address"]["city"] == "Warsaw"


def test_nested_user_preserves_initial_state(copied_user):
    assert copied_user["address"]["city"] == "Warsaw"