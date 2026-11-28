import pytest

from gulfid.exceptions import (
    InvalidChecksum,
    InvalidComponent,
    InvalidFormat,
    InvalidLength,
)
from gulfid.sa import national_id, vat

# All numbers below are synthetic. Never add a real person's ID to the tests.


@pytest.mark.parametrize(
    "number, expected_kind",
    [
        ("1012345672", "citizen"),
        ("1098765439", "citizen"),
        ("2123456788", "resident"),
    ],
)
def test_national_id_valid(number, expected_kind):
    assert national_id.validate(number) == number
    assert national_id.is_valid(number)
    assert national_id.kind(number) == expected_kind
    assert national_id.calc_check_digit(number[:9]) == number[9]


@pytest.mark.parametrize(
    "number, error",
    [
        ("1012345673", InvalidChecksum),
        ("3012345672", InvalidComponent),
        ("101234567", InvalidLength),
        ("10123456722", InvalidLength),
        ("10123A5672", InvalidFormat),
    ],
)
def test_national_id_invalid(number, error):
    with pytest.raises(error):
        national_id.validate(number)
    assert not national_id.is_valid(number)


def test_national_id_kind_validates_first():
    with pytest.raises(InvalidChecksum):
        national_id.kind("1012345673")


@pytest.mark.parametrize("number", ["300000000000003", "310122393500003"])
def test_vat_valid(number):
    assert vat.validate(number) == number
    assert vat.is_valid(number)


@pytest.mark.parametrize(
    "number, error",
    [
        ("100000000000003", InvalidComponent),
        ("300000000000001", InvalidComponent),
        ("30000000000003", InvalidLength),
        ("30000000000000C", InvalidFormat),
    ],
)
def test_vat_invalid(number, error):
    with pytest.raises(error):
        vat.validate(number)
    assert not vat.is_valid(number)
