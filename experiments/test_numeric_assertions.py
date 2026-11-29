
from decimal import Decimal, ROUND_HALF_UP

import pytest


def test_float_exact_comparison():
    # Arrange
    expected = 0.3

    # Act
    actual = 0.1 + 0.2

    # Assert
    assert actual == expected


def test_float_approximate_comparison():
    # Arrange
    expected = 0.3

    # Act
    actual = 0.1 + 0.2

    # Assert
    assert actual == pytest.approx(expected)


def test_decimal_exact_comparison():
    # Arrange
    expected = Decimal("0.3")

    # Act
    actual = Decimal("0.1") + Decimal("0.2")

    # Assert
    assert actual == expected



def test_calculate_discounted_order_price():
    # Arrange
    expected = Decimal("50.97")
    unit_price = Decimal("19.99")
    quantity = 3
    discount = Decimal("0.15")

    # Act
    order_without_discount = unit_price * quantity

    order_with_discount = (
            order_without_discount * (1 - discount)
    )

    rounded_value = order_with_discount.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )

    # Assert
    assert rounded_value == expected
