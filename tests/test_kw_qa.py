import datetime

import pytest

from gulfid.exceptions import (
    InvalidChecksum,
    InvalidComponent,
    InvalidFormat,
    InvalidLength,
)
from gulfid.kw import civil_id
from gulfid.qa import qid

# All numbers below are synthetic. Never add a real person's ID to the tests.


@pytest.mark.parametrize(
    "number, born",
    [
        ("297010512341", datetime.date(1997, 1, 5)),
        ("305061500014", datetime.date(2005, 6, 15)),
        ("285123100425", datetime.date(1985, 12, 31)),
        ("300010100077", datetime.date(2000, 1, 1)),
    ],
)
def test_civil_id_valid(number, born):
    assert civil_id.validate(number) == number
    assert civil_id.is_valid(number)
    assert civil_id.birth_date(number) == born
    assert civil_id.calc_check_digit(number[:11]) == number[11]


@pytest.mark.parametrize(
    "number, error",
    [
        ("297010512345", InvalidChecksum),
        ("497010512341", InvalidComponent),  # unknown century digit
        ("297130512341", InvalidComponent),  # month 13
        ("290022911111", InvalidComponent),  # 29 February 1990
        ("29701051234", InvalidLength),
        ("29701051234X", InvalidFormat),
    ],
)
def test_civil_id_invalid(number, error):
    with pytest.raises(error):
        civil_id.validate(number)
    assert not civil_id.is_valid(number)


def test_civil_id_century_digit():
    assert civil_id._birth_date("185010100000").year == 1885


def test_civil_id_without_possible_check_digit():
    # The weighted sum of these 11 digits is a multiple of 11, so the check
    # value is 11 and no single digit can complete the number.
    partial = "29001010007"
    assert civil_id._checksum(partial) > 9
    with pytest.raises(InvalidComponent):
        civil_id.calc_check_digit(partial)
    assert not any(civil_id.is_valid(partial + d) for d in "0123456789")


@pytest.mark.parametrize(
    "number, expected",
    [
        ("28463400123", (1984, "634", "00123")),
        ("30135600045", (2001, "356", "00045")),
    ],
)
def test_qid_valid(number, expected):
    assert qid.validate(number) == number
    assert qid.is_valid(number)
    assert qid.parse(number) == expected


@pytest.mark.parametrize(
    "number, error",
    [
        ("48463400123", InvalidComponent),
        ("28400000123", InvalidComponent),
        ("2846340012", InvalidLength),
        ("2846340012A", InvalidFormat),
    ],
)
def test_qid_invalid(number, error):
    with pytest.raises(error):
        qid.validate(number)
    assert not qid.is_valid(number)
