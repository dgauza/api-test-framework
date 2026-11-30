def test_response_status():
    actual_status = 404
    expected_status = 200

    assert actual_status == expected_status


def test_response_body():
    actual_body = {
        "id": 1,
        "username": "John",
        "active": False
    }

    expected_body = {
        "id": 1,
        "username": "John",
        "active": True
    }

    assert actual_body == expected_body
