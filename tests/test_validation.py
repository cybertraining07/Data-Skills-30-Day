
import pytest

from day02_validation_functions import (
    validate_quantity,
    validate_price,
    validate_product,
)


@pytest.mark.parametrize(
    "value, expected",
    [
        (2, "Valid"),
        (5, "Valid"),
        (-1, "Invalid: quantity must be positive"),
        (0, "Invalid: quantity must be positive"),
        ("two", "Invalid: quantity must be numeric"),
        (None, "Invalid: quantity is missing"),
        (float("nan"), "Invalid: quantity is missing"),
    ],
)
def test_validate_quantity(value, expected):
    assert validate_quantity(value) == expected


@pytest.mark.parametrize(
    "value, expected",
    [
        (900, "Valid"),
        (50, "Valid"),
        (-20, "Invalid: price must be positive"),
        (0, "Invalid: price must be positive"),
        ("unknown", "Invalid: price must be numeric"),
        (None, "Invalid: price is missing"),
        (float("nan"), "Invalid: price is missing"),
    ],
)
def test_validate_price(value, expected):
    assert validate_price(value) == expected


@pytest.mark.parametrize(
    "value, expected",
    [
        ("Laptop", "Valid"),
        ("Mouse", "Valid"),
        ("", "Needs Review: missing product"),
        (None, "Needs Review: missing product"),
        ("   ", "Needs Review: missing product"),
    ],
)
def test_validate_product(value, expected):
    assert validate_product(value) == expected
