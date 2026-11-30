from http import HTTPStatus
import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.mark.smoke
@pytest.mark.regression
def test_get_existing_user():
    # Arrange
    expected_user_id = 1

    # Act
    response = requests.get(
        f"{BASE_URL}/users/{expected_user_id}",
        timeout=5
    )

    # Assert
    assert response.status_code == 200
    assert response.json()["id"] == expected_user_id

@pytest.mark.regression
def test_get_non_existing_user():
    # Arrange
    user_id = 99999

    # Act
    response = requests.get(
        f"{BASE_URL}/users/{user_id}",
        timeout=5
    )

    # Assert
    assert response.status_code == 404

@pytest.mark.regression
def test_get_all_users():
    # Arrange
    url = f"{BASE_URL}/users"

    # Act
    response = requests.get(url, timeout=5)

    # Assert
    assert response.status_code == 200

    users = response.json()

    assert isinstance(users, list)
    assert len(users) > 0

@pytest.mark.regression
def test_get_users_by_username():
    # Arrange
    username = "Bret"
    expected_user_id = 1

    # Act
    response = requests.get(
        f"{BASE_URL}/users",
        params={"username": username},
        timeout=5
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
def test_create_user():
    # Arrange
    payload = {
        "name": "John Smith",
        "username": "JohnS",
        "email": "john@example.com"
    }

    # Act
    response = requests.post(
        f"{BASE_URL}/users",
        json=payload,
        timeout=5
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
def test_replace_user():
    # Arrange
    user_id = 1

    payload = {
        "name": "Michael Johnson",
        "username": "MichaelJ",
        "email": "michael@example.com"
    }

    # Act
    response = requests.put(
        f"{BASE_URL}/users/{user_id}",
        json=payload,
        timeout=5
    )

    # Assert
    assert response.status_code == 200

    user = response.json()

    assert isinstance(user, dict)
    assert user["id"] == user_id

    for key, value in payload.items():
        assert user[key] == value

@pytest.mark.regression
@pytest.mark.skip(
    reason="JSONPlaceholder does not persist data changes"
)
def test_replace_user_persistence():
    # Arrange
    user_id = 1

    payload = {
        "name": "Michael Johnson",
        "username": "MichaelJ",
        "email": "michael@example.com"
    }

    url = f"{BASE_URL}/users/{user_id}"

    # Update user
    put_response = requests.put(
        url,
        json=payload,
        timeout=5
    )

    assert put_response.status_code == 200

    # Retrieve user
    get_response = requests.get(
        url,
        timeout=5
    )

    assert get_response.status_code == 200

    # Verify persisted data
    user = get_response.json()

    assert user["email"] == payload["email"]

@pytest.mark.smoke
@pytest.mark.regression
def test_update_user_email():
    # Arrange
    user_id = 1
    url = f"{BASE_URL}/users/{user_id}"

    original_response = requests.get(url, timeout=5)

    assert original_response.status_code == 200

    original_user = original_response.json()

    assert isinstance(original_user, dict)
    assert original_user["id"] == user_id

    payload = {
        "email": "updated@example.com"
    }

    assert original_user["email"] != payload["email"]

    # Act
    patch_response = requests.patch(
        url,
        json=payload,
        timeout=5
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
def test_delete_user():
    # Arrange
    user_id = 1

    # Act
    response = requests.delete(
        f"{BASE_URL}/users/{user_id}",
        timeout=5
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {}

@pytest.mark.regression
@pytest.mark.skip(
    reason="JSONPlaceholder does not persist data changes"
)
def test_delete_user_persistence():
    # Arrange
    user_id = 1
    url = f"{BASE_URL}/users/{user_id}"


    # Act for first GET operation
    get_response_before_delete = requests.get(url, timeout=5)

    # Assert after first GET
    assert get_response_before_delete.status_code == 200
    assert isinstance(get_response_before_delete.json(), dict)
    assert get_response_before_delete.json()["id"] == user_id


    # Act for DELETE operation
    delete_response = requests.delete(url, timeout=5)

    # Assert after first DELETE
    assert delete_response.status_code == 200
    assert delete_response.json() == {}


    # Act for second GET operation
    get_response_after_delete = requests.get(url, timeout=5)

    # Assert after second GET
    assert get_response_after_delete.status_code == 404

@pytest.mark.regression
def test_get_users_by_non_existing_username():
    # Arrange
    username = "NonExistingUser123456"

    # Act
    response = requests.get(
        f"{BASE_URL}/users",
        params={"username": username},
        timeout=5
    )

    # Assert

    assert response.status_code == 200

    users = response.json()

    assert isinstance(users, list)
    assert len(users) == 0

@pytest.mark.regression
def test_get_non_existing_endpoint():
    # Arrange
    url = f"{BASE_URL}/non-existing-endpoint"

    # Act
    response = requests.get(url, timeout=5)

    # Assert
    assert response.status_code == 404