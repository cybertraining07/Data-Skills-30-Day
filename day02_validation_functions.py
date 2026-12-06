
import math
import pandas as pd


def validate_quantity(value):
    """Check whether quantity is a finite positive number."""
    if pd.isna(value):
        return "Invalid: quantity is missing"

    try:
        quantity = float(value)

        if not math.isfinite(quantity):
            return "Invalid: quantity must be finite"

        if quantity <= 0:
            return "Invalid: quantity must be positive"

        return "Valid"

    except (ValueError, TypeError):
        return "Invalid: quantity must be numeric"


def validate_price(value):
    """Check whether price is a finite positive number."""
    if pd.isna(value):
        return "Invalid: price is missing"

    try:
        price = float(value)

        if not math.isfinite(price):
            return "Invalid: price must be finite"

        if price <= 0:
            return "Invalid: price must be positive"

        return "Valid"

    except (ValueError, TypeError):
        return "Invalid: price must be numeric"


def validate_product(value):
    """Check whether product name exists."""
    if pd.isna(value) or str(value).strip() == "":
        return "Needs Review: missing product"

    return "Valid"


if __name__ == "__main__":
    print("Quantity:", validate_quantity(2))
    print("Price:", validate_price(900))
    print("Product:", validate_product("Laptop"))
