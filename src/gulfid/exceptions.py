"""Exceptions raised by gulfid validators.

Every error derives from :class:`ValidationError`, which is itself a
``ValueError``, so callers can catch as broadly or as narrowly as they like.
"""

from __future__ import annotations


class ValidationError(ValueError):
    """Base class for every validation failure."""

    message = "The number is invalid."

    def __init__(self, message: str | None = None) -> None:
        super().__init__(message or self.message)


class InvalidFormat(ValidationError):
    """The number contains characters or a layout that is not allowed."""

    message = "The number has an invalid format."


class InvalidLength(InvalidFormat):
    """The number is too short or too long."""

    message = "The number has an invalid length."


class InvalidChecksum(ValidationError):
    """The check digit or checksum does not match the rest of the number."""

    message = "The number's check digit or checksum is invalid."


class InvalidComponent(ValidationError):
    """One part of the number (a prefix, date, country code...) is invalid."""

    message = "One of the parts of the number is invalid."
