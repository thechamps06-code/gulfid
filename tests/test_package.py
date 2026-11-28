import pytest

import gulfid


def test_version():
    assert gulfid.__version__


@pytest.mark.parametrize(
    "number, expected",
    [
        ("784-1980-1234567-8", ["ae.emirates_id"]),
        ("100123456700003", ["ae.trn"]),
        ("300000000000003", ["sa.vat"]),
        ("1012345672", ["sa.national_id"]),
        ("297010512341", ["kw.civil_id"]),
        ("28463400123", ["qa.qid"]),
        ("AE070331234567890123456", ["iban"]),
        ("not a number", []),
        ("", []),
    ],
)
def test_identify(number, expected):
    assert gulfid.identify(number) == expected


def test_every_validator_has_the_common_api():
    for name, module in gulfid.VALIDATORS.items():
        for function in ("compact", "validate", "is_valid", "format"):
            assert callable(getattr(module, function)), (name, function)


def test_errors_are_value_errors():
    with pytest.raises(ValueError):
        gulfid.ae.emirates_id.validate("123")
    assert issubclass(gulfid.InvalidLength, gulfid.InvalidFormat)
    assert issubclass(gulfid.InvalidChecksum, gulfid.ValidationError)
