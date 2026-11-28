# gulfid

Validate and parse identifiers used in the Gulf: Emirates ID, UAE TRN, Saudi
National ID and Iqama, Saudi VAT numbers, Kuwait Civil ID, Qatar ID and Gulf
IBANs.

Pure Python, no dependencies, Python 3.10+.

```python
from gulfid.ae import emirates_id

emirates_id.is_valid("784-1980-1234567-8")   # True
emirates_id.validate("784-1980-1234567-8")   # "784198012345678"
emirates_id.format("784198012345678")        # "784-1980-1234567-8"
```

## Why

General-purpose libraries such as
[python-stdnum](https://github.com/arthurdejong/python-stdnum) cover a long
list of countries, but not the national IDs and tax numbers of the UAE, Saudi
Arabia, Kuwait or Qatar. Teams building sign-up forms, KYC flows and data
pipelines in the region end up copying the same regular expressions between
projects. This package puts those rules in one tested place.

## Install

Not on PyPI yet. Install from GitHub:

```
pip install git+https://github.com/thechamps06-code/gulfid.git
```

## What is supported

| Module | Identifier | What is checked |
| --- | --- | --- |
| `gulfid.ae.emirates_id` | Emirates ID | 15 digits, `784` prefix, Luhn check digit |
| `gulfid.ae.trn` | UAE Tax Registration Number | 15 digits, starts with `1`, ends with `03` |
| `gulfid.sa.national_id` | Saudi National ID and Iqama | 10 digits, starts with `1` or `2`, Luhn check digit |
| `gulfid.sa.vat` | Saudi VAT number | 15 digits, starts and ends with `3` |
| `gulfid.kw.civil_id` | Kuwait Civil ID | 12 digits, real birth date, mod-11 check digit |
| `gulfid.qa.qid` | Qatar ID | 11 digits, century digit, nationality code |
| `gulfid.iban` | IBAN for AE, SA, KW, QA, BH, OM | Country length and layout, mod-97 check digits |

## Usage

Every module has the same four functions:

- `validate(number)` returns the compact number, or raises an error.
- `is_valid(number)` returns `True` or `False` and never raises.
- `compact(number)` strips spaces and separators.
- `format(number)` returns the number the way it is usually printed.

Input may contain spaces, hyphens, and Arabic-Indic digits (`٠١٢٣٤٥٦٧٨٩`).

```python
from gulfid import iban
from gulfid.kw import civil_id
from gulfid.qa import qid
from gulfid.sa import national_id

national_id.kind("2123456788")            # "resident"
civil_id.birth_date("297010512341")       # datetime.date(1997, 1, 5)
qid.parse("28463400123")                  # QID(birth_year=1984, nationality_code='634', sequence='00123')
iban.bank_code("KW81CBKU0000000000001234560101")   # "CBKU"
iban.format("SA0380000000608010167519")   # "SA03 8000 0000 6080 1016 7519"
```

Errors tell you what went wrong:

```python
from gulfid import InvalidChecksum, ValidationError
from gulfid.ae import emirates_id

try:
    emirates_id.validate("784-1980-1234567-9")
except InvalidChecksum:
    print("Typo somewhere in the number")
except ValidationError as error:
    print(error)
```

All errors derive from `ValidationError`, which is a `ValueError`:
`InvalidFormat`, `InvalidLength`, `InvalidChecksum` and `InvalidComponent`.

To find out what an unknown value could be:

```python
import gulfid

gulfid.identify("AE07 0331 2345 6789 0123 456")   # ["iban"]
```

## Limits you should know about

- **Well formed is not the same as real.** A number that passes was typed
  plausibly. It may never have been issued. Only the issuing authority can
  confirm that.
- **Emirates ID check digit.** No official specification is public. Luhn is
  what Microsoft Purview and most validators use, but there are isolated
  reports of genuine cards that fail it. Pass `checksum=False` if rejecting a
  real card is worse for you than accepting a typo.
- **Emirates ID year.** The four digits after `784` are usually the birth
  year, but the authority has said they do not always match.
- **UAE TRN, Saudi VAT and Qatar ID have no public check digit.** Those
  modules check the layout only.
- **Phone numbers are out of scope.** Use
  [phonenumbers](https://github.com/daviddrysdale/python-phonenumbers), which
  already handles every Gulf country well.

## Sources

- Emirates ID: [Microsoft Purview definition](https://learn.microsoft.com/en-in/purview/sit-defn-uae-identity-card-number),
  [Gulf News on the year digits](https://gulfnews.com/amp/story/uae%2Fgovernment%2Fid-number-may-not-be-amended-eida-says-1.1654705),
  [report of cards failing Luhn](https://gist.github.com/geordee/e51d111426de675c0c0f8503c2003047)
- UAE TRN: [PINT AE rule IBR-132-AE](https://docs.peppol.eu/poac/ae/v1.0.3/pint-ae/trn-invoice/rule/ibr-132-ae)
- Saudi VAT: [Tally Solutions guide](https://tallysolutions.com/mena/saudi-vat/verify-vat-number-saudi-arabia/)
- Kuwait Civil ID: [django-localflavor](https://django-localflavor.readthedocs.io/en/stable/localflavor/kw/)
- Qatar ID: [Microsoft Purview definition](https://learn.microsoft.com/en-us/purview/sit-defn-qatari-id-card-number)
- IBAN: SWIFT IBAN registry and ISO 13616

## Contributing

New identifiers are welcome, and each one is a small, self-contained change.
Wanted: Bahrain CPR, Oman civil number, Saudi commercial registration, Kuwait
and Bahrain tax numbers. See [CONTRIBUTING.md](CONTRIBUTING.md).

Never put a real person's ID number in an issue, pull request or test.

## License

MIT. See [LICENSE](LICENSE).
