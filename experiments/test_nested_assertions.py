
from copy import deepcopy


EXPECTED_USER = {
    "id": 1,
    "name": "Leanne Graham",
    "address": {
        "city": "Gwenborough",
        "zipcode": "92998-3874"
    },
    "roles": ["USER", "CUSTOMER"]
}


def test_shallow_copy():
    # Arrange
    expected_user = deepcopy(EXPECTED_USER)
    actual_user = expected_user.copy()

    # Simulate incorrect API response
    actual_user["address"]["city"] = "Warsaw"

    # Diagnostics
    print(f"\nExpected: {expected_user}")
    print(f"Actual: {actual_user}")

    # Assert
    assert actual_user == expected_user


def test_deep_copy():
    # Arrange
    expected_user = deepcopy(EXPECTED_USER)
    actual_user = deepcopy(expected_user)

    # Simulate incorrect API response
    actual_user["address"]["city"] = "Warsaw"

    # Diagnostics
    print(f"\nExpected: {expected_user}")
    print(f"Actual: {actual_user}")

    # Assert
    assert actual_user == expected_user


def test_shallow_copy_roles():
    # Arrange
    expected_user = deepcopy(EXPECTED_USER)
    actual_user = expected_user.copy()

    # Simulate incorrect API response
    actual_user["roles"].append("admin")

    # Diagnostics
    print(f"\nExpected: {expected_user}")
    print(f"Actual: {actual_user}")

    # Assert
    assert actual_user == expected_user


def test_deep_copy_roles():
    # Arrange
    expected_user = deepcopy(EXPECTED_USER)
    actual_user = deepcopy(expected_user)

    # Simulate incorrect API response
    actual_user["roles"].append("admin")

    # Diagnostics
    print(f"\nExpected: {expected_user}")
    print(f"Actual: {actual_user}")

    # Assert
    assert actual_user == expected_user


def test_nested_dictionary_type_validation():
    # Arrange
    expected_user = deepcopy(EXPECTED_USER)
    actual_user = deepcopy(expected_user)

    # Simulate incorrect API response
    actual_user["id"] = True

    # Assert
    assert actual_user == expected_user



def test_user_address_validation():
    # Arrange
    expected_user = deepcopy(EXPECTED_USER)
    actual_user = deepcopy(expected_user)

    # Simulate API response
    actual_user["address"]["country"] = "Poland"

    # Assert
    assert isinstance(actual_user, dict)
    assert "address" in actual_user
    assert isinstance(actual_user["address"], dict)

    actual_address = actual_user["address"]
    expected_address = expected_user["address"]

    for key, expected_value in expected_address.items():
        assert key in actual_address, f"Missing field: {key}"

        assert type(actual_address[key]) is type(expected_value)
        assert actual_address[key] == expected_value



def test_validate_nested_user():
    # Arrange
    expected_user = deepcopy(EXPECTED_USER)
    actual_user = deepcopy(expected_user)

    # Assert - root object
    assert isinstance(actual_user, dict)

    # Assert - required fields
    for key in expected_user:
        assert key in actual_user, f"Missing field: {key}"

    # Assert - simple fields
    for key in ("id", "name"):
        assert type(actual_user[key]) is type(expected_user[key])
        assert actual_user[key] == expected_user[key]

    # Assert - nested address
    actual_address = actual_user["address"]
    expected_address = expected_user["address"]

    assert isinstance(actual_address, dict)

    for key, expected_value in expected_address.items():
        assert key in actual_address, f"Missing address field: {key}"

        actual_value = actual_address[key]

        assert type(actual_value) is type(expected_value)
        assert actual_value == expected_value

    # Assert - roles structure
    assert isinstance(actual_user["roles"], list)
