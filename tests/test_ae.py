import pytest

from gulfid.ae import emirates_id, trn
from gulfid.exceptions import (
    InvalidChecksum,
    InvalidComponent,
    InvalidFormat,
    InvalidLength,
)

# All numbers below are synthetic. Never add a real person's ID to the tests.
VALID_EMIRATES_IDS = ["784198012345678", "784200500000011", "784199576543211"]


@pytest.mark.parametrize("number", VALID_EMIRATES_IDS)
def test_emirates_id_valid(number):
    assert emirates_id.validate(number) == number
    assert emirates_id.is_valid(number)
    assert emirates_id.calc_check_digit(number[:14]) == number[14]


def test_emirates_id_accepts_separators_and_arabic_digits():
    assert emirates_id.validate("784-1980-1234567-8") == "784198012345678"
    assert emirates_id.validate("784 1980 1234567 8") == "784198012345678"
    arabic = "".join(chr(0x0660 + int(c)) for c in "784198012345678")
    assert emirates_id.validate(arabic) == "784198012345678"


@pytest.mark.parametrize(
    "number, error",
    [
        ("784198012345679", InvalidChecksum),
        ("78419801234567", InvalidLength),
        ("7841980123456788", InvalidLength),
        ("785198012345678", InvalidComponent),
        ("78419801234567X", InvalidFormat),
        ("", InvalidFormat),
    ],
)
def test_emirates_id_invalid(number, error):
    with pytest.raises(error):
        emirates_id.validate(number)
    assert not emirates_id.is_valid(number)


def test_emirates_id_checksum_can_be_skipped():
    assert emirates_id.is_valid("784198012345679", checksum=False)
    assert not emirates_id.is_valid("785198012345679", checksum=False)


def test_emirates_id_single_digit_typo_is_caught():
    original = "784198012345678"
    for position in range(3, 15):
        for digit in "0123456789":
            if digit == original[position]:
                continue
            typo = original[:position] + digit + original[position + 1 :]
            assert not emirates_id.is_valid(typo), typo


def test_emirates_id_format_and_parse():
    assert emirates_id.format("784198012345678") == "784-1980-1234567-8"
    parsed = emirates_id.parse("784-1980-1234567-8")
    assert parsed == ("784", 1980, "1234567", "8")
    assert parsed.year == 1980
    assert parsed.serial == "1234567"


def test_emirates_id_is_valid_never_raises():
    assert not emirates_id.is_valid(784198012345678)
    assert not emirates_id.is_valid(None)


@pytest.mark.parametrize("number", ["100123456700003", "104012345600003"])
def test_trn_valid(number):
    assert trn.validate(number) == number
    assert trn.is_valid(number)


def test_trn_format():
    assert trn.validate("100-1234-5670-0003") == "100123456700003"
    assert trn.format("100123456700003") == "100-1234-5670-0003"


@pytest.mark.parametrize(
    "number, error",
    [
        ("300123456700003", InvalidComponent),
        ("100123456700004", InvalidComponent),
        ("10012345670003", InvalidLength),
        ("10012345670000A", InvalidFormat),
    ],
)
def test_trn_invalid(number, error):
    with pytest.raises(error):
        trn.validate(number)
    assert not trn.is_valid(number)
