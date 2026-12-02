def test_user_name(user_data: dict[str, str]) -> None:
    print("TEST: Validating user name")

    assert user_data["name"] == "John Smith"


def test_user_email(user_data: dict[str, str]) -> None:
    print("TEST: Validating user email")

    assert user_data["email"] == "john@example.com"
