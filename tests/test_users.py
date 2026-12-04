from http import HTTPStatus
from jsonschema import validate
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
def test_get_existing_user(api_client, user_id):
    response = api_client.get(f"/users/{user_id}")

    assert response.status_code == HTTPStatus.OK
    assert response.json()["id"] == user_id

@pytest.mark.regression
def test_get_non_existing_user(api_client):
    # Arrange
    user_id = 99999

    # Act
    response = api_client.get(f"/users/{user_id}")

    # Assert
    assert response.status_code == HTTPStatus.NOT_FOUND

@pytest.mark.regression
def test_get_all_users(api_client):
    # Act
    response = api_client.get("/users")

    # Assert
    assert response.status_code == 200

    users = response.json()

    assert isinstance(users, list)
    assert len(users) > 0

@pytest.mark.regression
def test_get_users_by_username(api_client):
    # Arrange
    username = "Bret"
    expected_user_id = 1

    # Act
    response = api_client.get(
        "/users",
        params={"username": username}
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
@pytest.mark.parametrize(
    "overrides",
    [
        pytest.param({}, id="generated"),
        pytest.param({"email": "qa@example.com"}, id="custom_email"),
    ],
)
def test_create_user(
        api_client,
        user_payload_factory,
        create_user_response_schema,
        overrides
):
    # Arrange
    payload = user_payload_factory(**overrides)

    for field, expected_value in overrides.items():
        assert payload[field] == expected_value


    # Act
    response = api_client.post(
        "/users",
        json=payload
    )

    # Assert
    assert response.status_code == HTTPStatus.CREATED

    user = response.json()

    validate(
        instance=user,
        schema=create_user_response_schema
    )

    for key, value in payload.items():
        assert user[key] == value, (
            f"Incorrect value for field: {key}"
        )

    assert type(user["id"]) is int

@pytest.mark.regression
def test_replace_user(api_client):
    # Arrange
    user_id = 1

    payload = {
        "name": "Michael Johnson",
        "username": "MichaelJ",
        "email": "michael@example.com"
    }

    # Act
    response = api_client.put(
        f"/users/{user_id}",
        json=payload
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
def test_replace_user_persistence(api_client):
    # Arrange
    user_id = 1

    payload = {
        "name": "Michael Johnson",
        "username": "MichaelJ",
        "email": "michael@example.com"
    }

    url = f"/users/{user_id}"

    # Update user
    put_response = api_client.put(
        url,
        json=payload
    )


    assert put_response.status_code == 200

    # Retrieve user
    get_response = api_client.get(
        url
    )

    assert get_response.status_code == 200

    # Verify persisted data
    user = get_response.json()

    assert user["email"] == payload["email"]

@pytest.mark.smoke
@pytest.mark.regression
def test_update_user_email(api_client):
    # Arrange
    user_id = 1
    url = f"/users/{user_id}"

    original_response = api_client.get(url)

    assert original_response.status_code == 200

    original_user = original_response.json()

    assert isinstance(original_user, dict)
    assert original_user["id"] == user_id

    payload = {
        "email": "updated@example.com"
    }

    assert original_user["email"] != payload["email"]

    # Act
    patch_response = api_client.patch(
        url,
        json=payload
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
def test_delete_user(api_client):
    # Arrange
    user_id = 1

    # Act
    response = api_client.delete(
        f"/users/{user_id}"
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {}

@pytest.mark.regression
@pytest.mark.skip(
    reason="JSONPlaceholder does not persist data changes"
)
def test_delete_user_persistence(api_client):
    # Arrange
    user_id = 1
    url = f"/users/{user_id}"


    # Act for first GET operation
    get_response_before_delete = api_client.get(url)

    # Assert after first GET
    assert get_response_before_delete.status_code == 200
    assert isinstance(get_response_before_delete.json(), dict)
    assert get_response_before_delete.json()["id"] == user_id


    # Act for DELETE operation
    delete_response = api_client.delete(url)

    # Assert after first DELETE
    assert delete_response.status_code == 200
    assert delete_response.json() == {}


    # Act for second GET operation
    get_response_after_delete = api_client.get(url)

    # Assert after second GET
    assert get_response_after_delete.status_code == 404

@pytest.mark.regression
def test_get_users_by_non_existing_username(api_client):
    # Arrange
    username = "NonExistingUser123456"

    # Act
    response = api_client.get(
        "/users",
        params={"username": username}
    )

    # Assert

    assert response.status_code == 200

    users = response.json()

    assert isinstance(users, list)
    assert len(users) == 0

@pytest.mark.regression
def test_get_non_existing_endpoint(api_client):
    # Arrange

    url = "/non-existing-endpoint"

    # Act
    response = api_client.get(url)

    # Assert
    assert response.status_code == 404