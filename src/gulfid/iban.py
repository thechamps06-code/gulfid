"""IBANs for the six Gulf Cooperation Council countries.

Supports the United Arab Emirates (AE), Saudi Arabia (SA), Kuwait (KW),
Qatar (QA), Bahrain (BH) and Oman (OM). Each IBAN is checked for its
country-specific length and layout, as listed in the SWIFT IBAN registry,
and for the ISO 13616 mod-97 check digits.

IBANs from other countries are rejected with :class:`InvalidComponent`. For
worldwide coverage use a general-purpose library such as ``schwifty`` or
``python-stdnum``.

>>> validate("AE07 0331 2345 6789 0123 456")
'AE070331234567890123456'
>>> bank_code("KW81CBKU0000000000001234560101")
'CBKU'
>>> format("SA0380000000608010167519")
'SA03 8000 0000 6080 1016 7519'
>>> is_valid("AE080331234567890123456")
False
"""

from __future__ import annotations

import re
from typing import NamedTuple

from ._util import clean
from .exceptions import (
    InvalidChecksum,
    InvalidComponent,
    InvalidFormat,
    InvalidLength,
    ValidationError,
)


class _Structure(NamedTuple):
    length: int  # total IBAN length, including country code and check digits
    bban: re.Pattern[str]  # layout of everything after the check digits
    bank_code_length: int


_STRUCTURES = {
    "AE": _Structure(23, re.compile(r"[0-9]{3}[0-9]{16}"), 3),
    "SA": _Structure(24, re.compile(r"[0-9]{2}[0-9A-Z]{18}"), 2),
    "KW": _Structure(30, re.compile(r"[A-Z]{4}[0-9A-Z]{22}"), 4),
    "QA": _Structure(29, re.compile(r"[A-Z]{4}[0-9A-Z]{21}"), 4),
    "BH": _Structure(22, re.compile(r"[A-Z]{4}[0-9A-Z]{14}"), 4),
    "OM": _Structure(23, re.compile(r"[0-9]{3}[0-9A-Z]{16}"), 3),
}

#: The ISO 3166-1 alpha-2 codes this module accepts.
COUNTRIES = tuple(_STRUCTURES)

_SHAPE = re.compile(r"[A-Z]{2}[0-9]{2}[0-9A-Z]+")


def compact(number: str) -> str:
    """Remove separators and whitespace and upper-case the letters."""
    return clean(number).upper()


def _mod97(number: str) -> int:
    """Return the ISO 7064 mod 97-10 remainder of a rearranged IBAN."""
    rearranged = number[4:] + number[:4]
    return int("".join(str(int(char, 36)) for char in rearranged)) % 97


def calc_check_digits(country: str, bban: str) -> str:
    """Return the two check digits for a country code and BBAN."""
    country = country.upper()
    bban = compact(bban)
    if country not in _STRUCTURES:
        raise InvalidComponent("%r is not a supported Gulf country code." % country)
    if not _STRUCTURES[country].bban.fullmatch(bban):
        raise InvalidFormat("The BBAN does not match the layout for %s." % country)
    return "%02d" % (98 - _mod97(country + "00" + bban))


def validate(number: str, country: str | None = None) -> str:
    """Return the compact IBAN, or raise a ``ValidationError``.

    Pass ``country`` (for example ``"AE"``) to also require that the IBAN
    belongs to that country.
    """
    number = compact(number)
    if not _SHAPE.fullmatch(number):
        raise InvalidFormat()
    code = number[:2]
    if code not in _STRUCTURES:
        raise InvalidComponent("%s is not a supported Gulf country code." % code)
    if country is not None and code != country.upper():
        raise InvalidComponent("Expected an IBAN for %s." % country.upper())
    structure = _STRUCTURES[code]
    if len(number) != structure.length:
        raise InvalidLength(
            "An IBAN for %s has %d characters." % (code, structure.length)
        )
    if not structure.bban.fullmatch(number[4:]):
        raise InvalidFormat("The IBAN does not match the layout for %s." % code)
    if _mod97(number) != 1:
        raise InvalidChecksum()
    return number


def is_valid(number: str, country: str | None = None) -> bool:
    """Return True when ``number`` is a well-formed Gulf IBAN."""
    try:
        return bool(validate(number, country))
    except ValidationError:
        return False


def country_code(number: str) -> str:
    """Validate ``number`` and return its two-letter country code."""
    return validate(number)[:2]


def bank_code(number: str) -> str:
    """Validate ``number`` and return the bank identifier inside it."""
    number = validate(number)
    return number[4 : 4 + _STRUCTURES[number[:2]].bank_code_length]


def format(number: str) -> str:
    """Return the IBAN in groups of four characters."""
    number = compact(number)
    return " ".join(number[i : i + 4] for i in range(0, len(number), 4))
