"""Saudi National ID and Iqama (resident ID) number.

A 10-digit number. The first digit tells the two apart:

* ``1`` is a National ID, issued to Saudi citizens.
* ``2`` is an Iqama, issued to residents.

The last digit is a Luhn check digit.

>>> validate("1012345672")
'1012345672'
>>> kind("2123456788")
'resident'
>>> is_valid("1012345673")
False
"""

from __future__ import annotations

from .._util import clean, is_digits, luhn_check_digit, luhn_checksum
from ..exceptions import (
    InvalidChecksum,
    InvalidComponent,
    InvalidFormat,
    InvalidLength,
    ValidationError,
)

_KINDS = {"1": "citizen", "2": "resident"}


def compact(number: str) -> str:
    """Remove separators and whitespace and normalise digits."""
    return clean(number)


def calc_check_digit(number: str) -> str:
    """Return the check digit for the first 9 digits of the number."""
    number = compact(number)
    if not is_digits(number):
        raise InvalidFormat()
    if len(number) != 9:
        raise InvalidLength("Expected the first 9 digits of the number.")
    return luhn_check_digit(number)


def validate(number: str) -> str:
    """Return the compact number, or raise a ``ValidationError``."""
    number = compact(number)
    if not is_digits(number):
        raise InvalidFormat()
    if len(number) != 10:
        raise InvalidLength("A Saudi National ID or Iqama has 10 digits.")
    if number[0] not in _KINDS:
        raise InvalidComponent("A Saudi National ID or Iqama starts with 1 or 2.")
    if luhn_checksum(number) != 0:
        raise InvalidChecksum()
    return number


def is_valid(number: str) -> bool:
    """Return True when ``number`` is a well-formed National ID or Iqama."""
    try:
        return bool(validate(number))
    except ValidationError:
        return False


def kind(number: str) -> str:
    """Validate ``number`` and return ``"citizen"`` or ``"resident"``."""
    return _KINDS[validate(number)[0]]


def format(number: str) -> str:
    """Return the compact number. This identifier has no printed grouping."""
    return compact(number)
