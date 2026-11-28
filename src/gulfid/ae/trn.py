"""UAE Tax Registration Number (TRN), also used as the UAE VAT number.

A 15-digit number issued by the Federal Tax Authority. The rule applied here
is the one in the UAE e-invoicing specification (PINT AE, rule IBR-132-AE):
15 digits, starting with ``1`` and ending with ``03``. In practice almost all
TRNs start with ``100``.

No check digit algorithm has been published, so this is a format check only.
To confirm a TRN is registered, use the Federal Tax Authority's lookup.

>>> validate("100-1234-5670-0003")
'100123456700003'
>>> is_valid("300123456700003")
False
>>> format("100123456700003")
'100-1234-5670-0003'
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
        raise InvalidLength("A UAE TRN has 15 digits.")
    if not number.startswith("1"):
        raise InvalidComponent("A UAE TRN starts with 1.")
    if not number.endswith("03"):
        raise InvalidComponent("A UAE TRN ends with 03.")
    return number


def is_valid(number: str) -> bool:
    """Return True when ``number`` is a well-formed UAE TRN."""
    try:
        return bool(validate(number))
    except ValidationError:
        return False


def format(number: str) -> str:
    """Return the number grouped as ``100-XXXX-XXXX-XXXX``."""
    number = compact(number)
    return "-".join((number[:3], number[3:7], number[7:11], number[11:]))
