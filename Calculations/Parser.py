from decimal import Decimal, InvalidOperation
import string

def parse_decimal(value: str) -> Decimal:
    try:
        number = Decimal(value)
    except InvalidOperation:
        raise ValueError("Please enter a valid number.")

    if not number.is_finite():
        raise ValueError("Infinite value error.")

    if number < 0:
        raise ValueError("No negative numbers please.")

    return number