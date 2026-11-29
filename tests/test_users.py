import requests

def test_get_existing_user():
    # Arrange
    url = "https://jsonplaceholder.typicode.com/users/1"
    expected_user_id = 1

    # Act
    response = requests.get(url, timeout=5)

    # Assert
    assert response.status_code == 200
    assert response.json()["id"] == expected_user_id