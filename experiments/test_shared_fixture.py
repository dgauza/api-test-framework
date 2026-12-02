def test_user_data_structure(user_data: dict[str, str]) -> None:
    print("TEST: Validating user data structure")

    assert set(user_data.keys()) == {"name", "email"}
