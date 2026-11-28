"""Qatar ID (QID) number.

An 11-digit number laid out as ``C YY NNN SSSSS``:

* ``C`` is the century of birth: ``2`` for the 1900s and ``3`` for the 2000s.
* ``YY`` is the last two digits of the birth year.
* ``NNN`` is the holder's nationality as an ISO 3166-1 numeric country code.
* ``SSSSS`` is a sequence number.

The QID has no check digit, so this is a format check only.

>>> validate("28463400123")
'28463400123'
>>> parse("28463400123")
QID(birth_year=1984, nationality_code='634', sequence='00123')
>>> is_valid("48463400123")
False
"""

from __future__ import annotations

from typing import NamedTuple

from .._util import clean, is_digits
from ..exceptions import (
    InvalidComponent,
    InvalidFormat,
    InvalidLength,
    ValidationError,
)

_CENTURIES = {"2": 1900, "3": 2000}


class QID(NamedTuple):
    """The parts of a Qatar ID."""

    birth_year: int
    nationality_code: str
    sequence: str


def compact(number: str) -> str:
    """Remove separators and whitespace and normalise digits."""
    return clean(number)


def validate(number: str) -> str:
    """Return the compact number, or raise a ``ValidationError``."""
    number = compact(number)
    if not is_digits(number):
        raise InvalidFormat()
    if len(number) != 11:
        raise InvalidLength("A Qatar ID has 11 digits.")
    if number[0] not in _CENTURIES:
        raise InvalidComponent("A Qatar ID starts with 2 or 3.")
    if number[3:6] == "000":
        raise InvalidComponent("000 is not a country code.")
    return number


def is_valid(number: str) -> bool:
    """Return True when ``number`` is a well-formed Qatar ID."""
    try:
        return bool(validate(number))
    except ValidationError:
        return False


def parse(number: str) -> QID:
    """Validate ``number`` and split it into its parts."""
    number = validate(number)
    return QID(
        birth_year=_CENTURIES[number[0]] + int(number[1:3]),
        nationality_code=number[3:6],
        sequence=number[6:],
    )


def format(number: str) -> str:
    """Return the compact number. This identifier has no printed grouping."""
    return compact(number)
