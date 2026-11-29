from copy import deepcopy

EXPECTED_USERS = [
    {"id": 1, "username": "Bret"},
    {"id": 7, "username": "Bret"}
]


def test_username_filter_weak_assertions():
    # Arrange
    username = "Bret"

    actual_users = [
        {"id": 1, "username": "Bret"}
    ]

    # Assert
    assert isinstance(actual_users, list)

    for user in actual_users:
        assert user["username"] == username



def test_username_filter_strong_assertions():
    # Arrange
    actual_users = deepcopy(EXPECTED_USERS)

    # Assert - structure and types
    assert isinstance(actual_users, list)

    for user in actual_users:
        assert isinstance(user, dict)
        assert "id" in user
        assert type(user["id"]) is int

    # Assert - collection content
    assert sorted(
        actual_users,
        key=lambda user: user["id"]
    ) == sorted(
        EXPECTED_USERS,
        key=lambda user: user["id"]
    )


