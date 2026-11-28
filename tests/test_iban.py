import pytest

from gulfid import iban
from gulfid.exceptions import (
    InvalidChecksum,
    InvalidComponent,
    InvalidFormat,
    InvalidLength,
)

# The example IBAN for each country from the SWIFT IBAN registry.
EXAMPLES = {
    "AE": ("AE070331234567890123456", "033"),
    "SA": ("SA0380000000608010167519", "80"),
    "KW": ("KW81CBKU0000000000001234560101", "CBKU"),
    "QA": ("QA58DOHB00001234567890ABCDEFG", "DOHB"),
    "BH": ("BH67BMAG00001299123456", "BMAG"),
    "OM": ("OM810180000001299123456", "018"),
}


def test_supported_countries():
    assert set(iban.COUNTRIES) == set(EXAMPLES)


@pytest.mark.parametrize("country", sorted(EXAMPLES))
def test_registry_examples(country):
    number, bank = EXAMPLES[country]
    assert iban.validate(number) == number
    assert iban.validate(number, country) == number
    assert iban.is_valid(number)
    assert iban.country_code(number) == country
    assert iban.bank_code(number) == bank
    assert iban.calc_check_digits(country, number[4:]) == number[2:4]


def test_accepts_spaces_and_lower_case():
    assert iban.validate("ae07 0331 2345 6789 0123 456") == "AE070331234567890123456"


def test_format():
    assert iban.format("SA0380000000608010167519") == "SA03 8000 0000 6080 1016 7519"
    assert iban.format("AE070331234567890123456") == "AE07 0331 2345 6789 0123 456"


@pytest.mark.parametrize(
    "number, error",
    [
        ("AE080331234567890123456", InvalidChecksum),
        ("AE07033123456789012345", InvalidLength),
        ("AE0703312345678901234567", InvalidLength),
        ("AE07033123456789012345A", InvalidFormat),  # AE accounts are numeric
        ("KW811234000000000000123456010", InvalidLength),
        ("KW81123400000000000012345601AB", InvalidFormat),  # bank code is letters
        ("GB82WEST12345698765432", InvalidComponent),  # valid, but not Gulf
        ("1234", InvalidFormat),
        ("", InvalidFormat),
    ],
)
def test_invalid(number, error):
    with pytest.raises(error):
        iban.validate(number)
    assert not iban.is_valid(number)


def test_country_mismatch():
    number = EXAMPLES["AE"][0]
    assert iban.is_valid(number, "ae")
    assert not iban.is_valid(number, "SA")
    with pytest.raises(InvalidComponent):
        iban.validate(number, "SA")


def test_calc_check_digits_rejects_bad_input():
    with pytest.raises(InvalidComponent):
        iban.calc_check_digits("GB", "WEST12345698765432")
    with pytest.raises(InvalidFormat):
        iban.calc_check_digits("AE", "123")
