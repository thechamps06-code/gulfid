"""Kuwait Civil ID number.

A 12-digit number laid out as ``C YYMMDD NNNN K``:

* ``C`` is the century of birth: ``1`` for the 1800s, ``2`` for the 1900s and
  ``3`` for the 2000s.
* ``YYMMDD`` is the date of birth.
* ``NNNN`` is a serial number.
* ``K`` is a check digit.

The check digit is ``11 - (weighted sum of the first 11 digits mod 11)`` with
the weights 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2. A result of 10 or 11 can never
match a single digit, so such numbers are never issued.

>>> validate("297010512341")
'297010512341'
>>> birth_date("297010512341")
datetime.date(1997, 1, 5)
>>> is_valid("297010512345")
False
"""

from __future__ import annotations

import datetime

from .._util import clean, is_digits
from ..exceptions import (
    InvalidChecksum,
    InvalidComponent,
    InvalidFormat,
    InvalidLength,
    ValidationError,
)

_WEIGHTS = (2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2)
_CENTURIES = {"1": 1800, "2": 1900, "3": 2000}


def compact(number: str) -> str:
    """Remove separators and whitespace and normalise digits."""
    return clean(number)


def _checksum(number: str) -> int:
    """Return the expected check value (1..11) for the first 11 digits."""
    total = sum(weight * int(digit) for weight, digit in zip(_WEIGHTS, number))
    return 11 - total % 11


def _birth_date(number: str) -> datetime.date:
    """Return the date of birth encoded in a compact number."""
    if number[0] not in _CENTURIES:
        raise InvalidComponent("A Kuwait Civil ID starts with 1, 2 or 3.")
    year = _CENTURIES[number[0]] + int(number[1:3])
    try:
        return datetime.date(year, int(number[3:5]), int(number[5:7]))
    except ValueError:
        raise InvalidComponent(
            "The date of birth in the number is not a real date."
        ) from None


def calc_check_digit(number: str) -> str:
    """Return the check digit for the first 11 digits of a Civil ID.

    Raises :class:`InvalidComponent` when no single digit can complete the
    number, which happens for roughly two in every eleven serials.
    """
    number = compact(number)
    if not is_digits(number):
        raise InvalidFormat()
    if len(number) != 11:
        raise InvalidLength("Expected the first 11 digits of the number.")
    check = _checksum(number)
    if check > 9:
        raise InvalidComponent("No check digit exists for these 11 digits.")
    return str(check)


def validate(number: str) -> str:
    """Return the compact number, or raise a ``ValidationError``."""
    number = compact(number)
    if not is_digits(number):
        raise InvalidFormat()
    if len(number) != 12:
        raise InvalidLength("A Kuwait Civil ID has 12 digits.")
    _birth_date(number)
    if _checksum(number[:11]) != int(number[11]):
        raise InvalidChecksum()
    return number


def is_valid(number: str) -> bool:
    """Return True when ``number`` is a well-formed Kuwait Civil ID."""
    try:
        return bool(validate(number))
    except ValidationError:
        return False


def birth_date(number: str) -> datetime.date:
    """Validate ``number`` and return the date of birth it encodes."""
    return _birth_date(validate(number))


def format(number: str) -> str:
    """Return the compact number. This identifier has no printed grouping."""
    return compact(number)
