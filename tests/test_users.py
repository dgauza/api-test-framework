from http import HTTPStatus

import pytest

@pytest.mark.regression
@pytest.mark.parametrize(
    "user_id",
    [
        pytest.param(1, marks=pytest.mark.smoke),
        2,
        3,
        4,
        5,
        6
    ]
)
def test_get_existing_user(
        http_session, base_url, api_timeout, user_id
):
    response = http_session.get(
        f"{base_url}/users/{user_id}",
        timeout=api_timeout
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json()["id"] == user_id

@pytest.mark.regression
def test_get_non_existing_user(
        http_session, base_url, api_timeout
):
    # Arrange
    user_id = 99999

    # Act
    response = http_session.get(
        f"{base_url}/users/{user_id}",
        timeout=api_timeout
    )

    # Assert
    assert response.status_code == 404

@pytest.mark.regression
def test_get_all_users(
        http_session, base_url, api_timeout
):
    # Arrange
    url = f"{base_url}/users"

    # Act
    response = http_session.get(
        url,
        timeout=api_timeout
    )

    # Assert
    assert response.status_code == 200

    users = response.json()

    assert isinstance(users, list)
    assert len(users) > 0

@pytest.mark.regression
def test_get_users_by_username(
        http_session, base_url, api_timeout
):
    # Arrange
    username = "Bret"
    expected_user_id = 1

    # Act
    response = http_session.get(
        f"{base_url}/users",
        params={"username": username},
        timeout=api_timeout
    )

    # Assert
    assert response.status_code == HTTPStatus.OK

    users = response.json()

    assert isinstance(users, list)
    assert users, "No users returned"

    for user in users:
        assert isinstance(user, dict)
        assert "id" in user
        assert type(user["id"]) is int
        assert user["username"] == username

    user_ids = [user["id"] for user in users]

    assert expected_user_id in user_ids
    assert len(user_ids) == len(set(user_ids)), (
        "Duplicated user IDs detected"
    )

@pytest.mark.smoke
@pytest.mark.regression
def test_create_user(
        http_session, base_url, api_timeout
):
    # Arrange
    payload = {
        "name": "John Smith",
        "username": "JohnS",
        "email": "john@example.com"
    }

    # Act
    response = http_session.post(
        f"{base_url}/users",
        json=payload,
        timeout=api_timeout
    )

    # Assert
    assert response.status_code == 201

    user = response.json()

    assert isinstance(user, dict)

    for key, value in payload.items():
        assert user[key] == value, f"Incorrect value for field: {key}"

    assert type(user["id"]) is int
    assert user["id"] > 0

@pytest.mark.regression
def test_replace_user(
        http_session, base_url, api_timeout
):
    # Arrange
    user_id = 1

    payload = {
        "name": "Michael Johnson",
        "username": "MichaelJ",
        "email": "michael@example.com"
    }

    # Act
    response = http_session.put(
        f"{base_url}/users/{user_id}",
        json=payload,
        timeout=api_timeout
    )

    # Assert
    assert response.status_code == HTTPStatus.OK

    user = response.json()

    assert isinstance(user, dict)
    assert user["id"] == user_id

    for key, value in payload.items():
        assert user[key] == value

@pytest.mark.regression
@pytest.mark.skip(
    reason="JSONPlaceholder does not persist data changes"
)
def test_replace_user_persistence(
        http_session, base_url, api_timeout
):
    # Arrange
    user_id = 1

    payload = {
        "name": "Michael Johnson",
        "username": "MichaelJ",
        "email": "michael@example.com"
    }

    url = f"{base_url}/users/{user_id}"

    # Update user
    put_response = http_session.put(
        url,
        json=payload,
        timeout=api_timeout
    )


    assert put_response.status_code == 200

    # Retrieve user
    get_response = http_session.get(
        url,
        timeout=api_timeout
    )

    assert get_response.status_code == 200

    # Verify persisted data
    user = get_response.json()

    assert user["email"] == payload["email"]

@pytest.mark.smoke
@pytest.mark.regression
def test_update_user_email(
        http_session, base_url, api_timeout
):
    # Arrange
    user_id = 1
    url = f"{base_url}/users/{user_id}"

    original_response = http_session.get(url, timeout=api_timeout)

    assert original_response.status_code == 200

    original_user = original_response.json()

    assert isinstance(original_user, dict)
    assert original_user["id"] == user_id

    payload = {
        "email": "updated@example.com"
    }

    assert original_user["email"] != payload["email"]

    # Act
    patch_response = http_session.patch(
        url,
        json=payload,
        timeout=api_timeout
    )

    # Assert
    assert patch_response.status_code == 200

    user = patch_response.json()

    assert isinstance(user, dict)

    # Verify modified fields
    for key, value in payload.items():
        assert user[key] == value, (
            f"Incorrect value for modified field: {key}"
        )

    # Verify unchanged fields
    for key, value in original_user.items():
        if key not in payload:
            assert user[key] == value, (
                f"Unexpected modification of field: {key}"
            )


@pytest.mark.smoke
@pytest.mark.regression
def test_delete_user(
        http_session, base_url, api_timeout
):
    # Arrange
    user_id = 1

    # Act
    response = http_session.delete(
        f"{base_url}/users/{user_id}",
        timeout=api_timeout
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {}

@pytest.mark.regression
@pytest.mark.skip(
    reason="JSONPlaceholder does not persist data changes"
)
def test_delete_user_persistence(
        http_session, base_url, api_timeout
):
    # Arrange
    user_id = 1
    url = f"{base_url}/users/{user_id}"


    # Act for first GET operation
    get_response_before_delete = http_session.get(url, timeout=api_timeout)

    # Assert after first GET
    assert get_response_before_delete.status_code == 200
    assert isinstance(get_response_before_delete.json(), dict)
    assert get_response_before_delete.json()["id"] == user_id


    # Act for DELETE operation
    delete_response = http_session.delete(url, timeout=api_timeout)

    # Assert after first DELETE
    assert delete_response.status_code == 200
    assert delete_response.json() == {}


    # Act for second GET operation
    get_response_after_delete = http_session.get(url, timeout=api_timeout)

    # Assert after second GET
    assert get_response_after_delete.status_code == 404

@pytest.mark.regression
def test_get_users_by_non_existing_username(
        http_session, base_url, api_timeout
):
    # Arrange
    username = "NonExistingUser123456"

    # Act
    response = http_session.get(
        f"{base_url}/users",
        params={"username": username},
        timeout=api_timeout
    )

    # Assert

    assert response.status_code == 200

    users = response.json()

    assert isinstance(users, list)
    assert len(users) == 0

@pytest.mark.regression
def test_get_non_existing_endpoint(
        http_session, base_url, api_timeout
):
    # Arrange
    url = f"{base_url}/non-existing-endpoint"

    # Act
    response = http_session.get(url, timeout=api_timeout)

    # Assert
    assert response.status_code == 404