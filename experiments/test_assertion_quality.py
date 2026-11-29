import json

import pytest

EXPECTED_USER = {
    "id": 1,
    "name": "Leanne Graham",
    "username": "Bret",
    "email": "bret@example.com"
}

INVALID_USER = {
    "id": 1,
    "name": None,
    "username": 12345,
    "email": "incorrect-email"
}


def test_weak_assertions_with_valid_data():
    # Arrange
    actual_user = EXPECTED_USER.copy()

    # Assert
    assert isinstance(actual_user, dict)
    assert actual_user["id"] == 1


def test_weak_assertions_with_invalid_data():
    # Arrange
    actual_user = INVALID_USER.copy()

    # Assert
    assert isinstance(actual_user, dict)
    assert actual_user["id"] == 1


def test_strong_assertions():
    # Arrange
    actual_user = INVALID_USER.copy()

    expected_user = EXPECTED_USER.copy()

    # Assert
    # Implement your assertions


    assert isinstance(actual_user, dict)
    # Assert all required fields
    for key in expected_user.keys():
        assert key in actual_user

    # Assert all field types
    for key, value in expected_user.items():
        assert type(actual_user[key]) is type(value)

    for key, value in expected_user.items():
        assert actual_user[key] == value


def test_soft_assertions():
    # Arrange
    actual_user = INVALID_USER.copy()
    expected_user = EXPECTED_USER.copy()

    errors = []

    # Assert
    assert isinstance(actual_user, dict)

    for key, expected_value in expected_user.items():

        if key not in actual_user:
            errors.append(f"Missing field: {key}")
            continue

        actual_value = actual_user[key]

        if type(actual_value) is not type(expected_value):
            errors.append(
                f"Incorrect type for field: {key}. "
                f"Expected: {type(expected_value).__name__}, "
                f"Actual: {type(actual_value).__name__}"
            )
            continue

        if actual_value != expected_value:
            errors.append(
                f"Incorrect value for field: {key}. "
                f"Expected: {expected_value}, "
                f"Actual: {actual_value}"
            )

        if errors:
            pytest.fail(
                "\n".join(errors),
                pytrace=False
            )