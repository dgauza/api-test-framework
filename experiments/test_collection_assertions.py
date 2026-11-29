from collections import Counter



def test_list_comparison():
    # Arrange
    expected_roles = ["USER", "CUSTOMER"]
    actual_roles = ["CUSTOMER", "USER"]

    # Assert
    assert actual_roles == expected_roles



def test_set_comparison():
    # Arrange
    expected_roles = ["USER", "CUSTOMER"]
    actual_roles = ["CUSTOMER", "USER", "USER"]

    # Assert
    assert set(actual_roles) == set(expected_roles)



def test_sorted_list_comparison():
    # Arrange
    expected_roles = ["USER", "CUSTOMER"]
    actual_roles = ["CUSTOMER", "USER", "USER"]

    # Assert
    assert sorted(actual_roles) == sorted(expected_roles)



def test_counter_comparison():
    # Arrange
    expected_roles = ["USER", "CUSTOMER"]
    actual_roles = ["CUSTOMER", "USER", "USER"]

    # Assert
    assert Counter(actual_roles) == Counter(expected_roles)



def test_product_collection_comparison():
    # Arrange
    expected_products = [
        {"id": 1, "name": "Laptop", "quantity": 2},
        {"id": 2, "name": "Monitor", "quantity": 1}
    ]

    actual_products = [
        {"id": 2, "name": "Monitor", "quantity": 1},
        {"id": 1, "name": "Laptop", "quantity": 2}
    ]

    # Assert
    assert sorted(
        actual_products,
        key=lambda product: product["id"]
    ) == sorted(
        expected_products,
        key=lambda product: product["id"]
    )
