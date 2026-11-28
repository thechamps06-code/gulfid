"""Helpers shared by the validator modules."""

from __future__ import annotations

from .exceptions import InvalidFormat

# Arabic-Indic (U+0660..U+0669) and Extended Arabic-Indic (U+06F0..U+06F9)
# digits are common in Gulf data entry, so they are mapped to ASCII digits.
_DIGIT_MAP = {0x0660 + i: str(i) for i in range(10)}
_DIGIT_MAP.update({0x06F0 + i: str(i) for i in range(10)})


def clean(number: str, separators: str = "-./") -> str:
    """Strip whitespace and separators and normalise Arabic digits to ASCII.

    Raises :class:`InvalidFormat` when ``number`` is not a string. Integers
    are rejected on purpose: they silently lose leading zeros.
    """
    if not isinstance(number, str):
        raise InvalidFormat(
            "Expected the number as a string, got %s." % type(number).__name__
        )
    number = number.translate(_DIGIT_MAP)
    return "".join(
        char for char in number if not char.isspace() and char not in separators
    )


def is_digits(number: str) -> bool:
    """Return True when ``number`` is a non-empty run of ASCII digits."""
    return number.isascii() and number.isdigit()


def luhn_checksum(number: str) -> int:
    """Return the Luhn sum of ``number`` modulo 10. Zero means it is valid."""
    total = 0
    for index, char in enumerate(reversed(number)):
        digit = int(char)
        if index % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit
    return total % 10


def luhn_check_digit(partial: str) -> str:
    """Return the Luhn check digit to append to ``partial``."""
    return str((10 - luhn_checksum(partial + "0")) % 10)
