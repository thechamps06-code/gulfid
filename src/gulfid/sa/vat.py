"""Saudi VAT registration number.

A 15-digit number issued by ZATCA that starts with ``3`` and ends with ``3``.

No check digit algorithm has been published, so this is a format check only.
To confirm a number is registered, use ZATCA's lookup.

>>> validate("300000000000003")
'300000000000003'
>>> is_valid("100000000000003")
False
"""

from __future__ import annotations

from .._util import clean, is_digits
from ..exceptions import (
    InvalidComponent,
    InvalidFormat,
    InvalidLength,
    ValidationError,
)


def compact(number: str) -> str:
    """Remove separators and whitespace and normalise digits."""
    return clean(number)


def validate(number: str) -> str:
    """Return the compact number, or raise a ``ValidationError``."""
    number = compact(number)
    if not is_digits(number):
        raise InvalidFormat()
    if len(number) != 15:
        raise InvalidLength("A Saudi VAT number has 15 digits.")
    if not number.startswith("3"):
        raise InvalidComponent("A Saudi VAT number starts with 3.")
    if not number.endswith("3"):
        raise InvalidComponent("A Saudi VAT number ends with 3.")
    return number


def is_valid(number: str) -> bool:
    """Return True when ``number`` is a well-formed Saudi VAT number."""
    try:
        return bool(validate(number))
    except ValidationError:
        return False


def format(number: str) -> str:
    """Return the compact number. This identifier has no printed grouping."""
    return compact(number)
