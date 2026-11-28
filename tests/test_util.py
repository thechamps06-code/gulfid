import pytest

from gulfid._util import clean, is_digits, luhn_check_digit, luhn_checksum
from gulfid.exceptions import InvalidFormat


def to_arabic_indic(number: str, base: int = 0x0660) -> str:
    return "".join(chr(base + int(c)) if c.isdigit() else c for c in number)


def test_clean_strips_separators_and_whitespace():
    assert clean(" 784-1980 1234567.8\t") == "784198012345678"


@pytest.mark.parametrize("base", [0x0660, 0x06F0])
def test_clean_normalises_arabic_digits(base):
    assert clean(to_arabic_indic("784-1980", base)) == "7841980"


@pytest.mark.parametrize("value", [784198012345678, None, 1.5, b"123"])
def test_clean_rejects_non_strings(value):
    with pytest.raises(InvalidFormat):
        clean(value)


def test_is_digits():
    assert is_digits("0123")
    assert not is_digits("")
    assert not is_digits("12a")
    # Non-ASCII digits must be normalised by clean() first.
    assert not is_digits(to_arabic_indic("123"))


def test_luhn_known_vector():
    # The worked example from the Luhn algorithm's Wikipedia article.
    assert luhn_check_digit("7992739871") == "3"
    assert luhn_checksum("79927398713") == 0
    assert luhn_checksum("79927398710") != 0
