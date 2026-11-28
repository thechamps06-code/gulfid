"""Emirates ID (UAE identity card number).

A 15-digit number usually written ``784-YYYY-NNNNNNN-C``:

* ``784`` is the ISO 3166-1 numeric code for the United Arab Emirates.
* ``YYYY`` is a year. It is normally the holder's birth year, but the issuing
  authority has said it does not always match, so treat it as a hint.
* ``NNNNNNN`` is a serial number.
* ``C`` is a check digit.

The check digit is validated with the Luhn algorithm, which is what Microsoft
Purview and most public validators apply. No official specification of the
check digit has been published, and there are isolated reports of genuine
cards that fail Luhn. If you would rather accept those than reject them, pass
``checksum=False``.

>>> validate("784-1980-1234567-8")
'784198012345678'
>>> is_valid("784-1980-1234567-9")
False
>>> format("784198012345678")
'784-1980-1234567-8'
"""

from __future__ import annotations

from typing import NamedTuple

from .._util import clean, is_digits, luhn_check_digit, luhn_checksum
from ..exceptions import (
    InvalidChecksum,
    InvalidComponent,
    InvalidFormat,
    InvalidLength,
    ValidationError,
)

COUNTRY_CODE = "784"


class EmiratesID(NamedTuple):
    """The parts of an Emirates ID."""

    country_code: str
    year: int
    serial: str
    check_digit: str


def compact(number: str) -> str:
    """Remove separators and whitespace and normalise digits."""
    return clean(number)


def calc_check_digit(number: str) -> str:
    """Return the check digit for the first 14 digits of an Emirates ID."""
    number = compact(number)
    if not is_digits(number):
        raise InvalidFormat()
    if len(number) != 14:
        raise InvalidLength("Expected the first 14 digits of the number.")
    return luhn_check_digit(number)


def validate(number: str, *, checksum: bool = True) -> str:
    """Return the compact number, or raise a ``ValidationError``."""
    number = compact(number)
    if not is_digits(number):
        raise InvalidFormat()
    if len(number) != 15:
        raise InvalidLength("An Emirates ID has 15 digits.")
    if not number.startswith(COUNTRY_CODE):
        raise InvalidComponent("An Emirates ID starts with 784.")
    if checksum and luhn_checksum(number) != 0:
        raise InvalidChecksum()
    return number


def is_valid(number: str, *, checksum: bool = True) -> bool:
    """Return True when ``number`` is a well-formed Emirates ID."""
    try:
        return bool(validate(number, checksum=checksum))
    except ValidationError:
        return False


def format(number: str) -> str:
    """Return the number in the printed ``784-YYYY-NNNNNNN-C`` layout."""
    number = compact(number)
    return "-".join((number[:3], number[3:7], number[7:14], number[14:]))


def parse(number: str, *, checksum: bool = True) -> EmiratesID:
    """Validate ``number`` and split it into its parts."""
    number = validate(number, checksum=checksum)
    return EmiratesID(
        country_code=number[:3],
        year=int(number[3:7]),
        serial=number[7:14],
        check_digit=number[14],
    )
