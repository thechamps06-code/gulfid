"""gulfid: validate and parse Gulf-region identifiers.

Each identifier lives in its own module and exposes the same small API::

    from gulfid.ae import emirates_id

    emirates_id.is_valid("784-1980-1234567-8")   # True
    emirates_id.validate("784-1980-1234567-8")   # "784198012345678"
    emirates_id.format("784198012345678")        # "784-1980-1234567-8"

``validate`` returns the compact number or raises a subclass of
:class:`gulfid.exceptions.ValidationError`; ``is_valid`` returns a bool.

Passing validation means a number is well formed. It never means the number
has been issued to a real person or organisation.
"""

from __future__ import annotations

from . import ae, exceptions, iban, kw, qa, sa
from .exceptions import (
    InvalidChecksum,
    InvalidComponent,
    InvalidFormat,
    InvalidLength,
    ValidationError,
)

__version__ = "0.1.0"

#: Every validator module, keyed by a stable dotted name.
VALIDATORS = {
    "ae.emirates_id": ae.emirates_id,
    "ae.trn": ae.trn,
    "sa.national_id": sa.national_id,
    "sa.vat": sa.vat,
    "kw.civil_id": kw.civil_id,
    "qa.qid": qa.qid,
    "iban": iban,
}


def identify(number: str) -> list[str]:
    """Return the names of every identifier type ``number`` is valid as.

    Useful when cleaning a column of mixed identifiers. The result is empty
    when nothing matches, and may hold more than one name when formats
    overlap.

    >>> identify("784-1980-1234567-8")
    ['ae.emirates_id']
    """
    return [name for name, module in VALIDATORS.items() if module.is_valid(number)]


__all__ = [
    "VALIDATORS",
    "InvalidChecksum",
    "InvalidComponent",
    "InvalidFormat",
    "InvalidLength",
    "ValidationError",
    "__version__",
    "ae",
    "exceptions",
    "iban",
    "identify",
    "kw",
    "qa",
    "sa",
]
