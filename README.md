# gulfid

Validators for ID numbers used in the Gulf: Emirates ID, UAE TRN, Saudi
ID/Iqama, Saudi VAT, Kuwait Civil ID, Qatar ID, and GCC IBANs.

No dependencies. Python 3.10+.

```python
from gulfid.ae import emirates_id

emirates_id.is_valid("784-1980-1234567-8")   # True
emirates_id.validate("784-1980-1234567-8")   # '784198012345678'
emirates_id.format("784198012345678")        # '784-1980-1234567-8'
```

## Install

```
pip install git+https://github.com/thechamps06-code/gulfid.git
```

## Supported

| Module | Identifier | Checks |
| --- | --- | --- |
| `gulfid.ae.emirates_id` | Emirates ID | 15 digits, `784` prefix, Luhn |
| `gulfid.ae.trn` | UAE TRN | 15 digits, starts `1`, ends `03` |
| `gulfid.sa.national_id` | Saudi National ID / Iqama | 10 digits, starts `1` or `2`, Luhn |
| `gulfid.sa.vat` | Saudi VAT number | 15 digits, starts and ends with `3` |
| `gulfid.kw.civil_id` | Kuwait Civil ID | 12 digits, birth date, mod 11 |
| `gulfid.qa.qid` | Qatar ID | 11 digits, century digit, nationality code |
| `gulfid.iban` | IBAN (AE, SA, KW, QA, BH, OM) | length, layout, mod 97 |

## API

Every module has the same functions:

- `validate(number)` - returns the compact number or raises
- `is_valid(number)` - returns a bool, never raises
- `compact(number)` - strips spaces and separators
- `format(number)` - the usual printed form

Spaces, hyphens and Arabic-Indic digits (`٠١٢٣٤٥٦٧٨٩`) are accepted as input.
Numbers must be strings. Ints are rejected because they drop leading zeros.

Some modules have extras:

```python
from gulfid import iban
from gulfid.kw import civil_id
from gulfid.qa import qid
from gulfid.sa import national_id

national_id.kind("2123456788")        # 'resident'
civil_id.birth_date("297010512341")   # datetime.date(1997, 1, 5)
qid.parse("28463400123")              # QID(birth_year=1984, nationality_code='634', sequence='00123')
iban.bank_code("KW81CBKU0000000000001234560101")   # 'CBKU'
iban.format("SA0380000000608010167519")            # 'SA03 8000 0000 6080 1016 7519'
```

Errors are all subclasses of `gulfid.ValidationError` (a `ValueError`):
`InvalidFormat`, `InvalidLength`, `InvalidChecksum`, `InvalidComponent`.

```python
from gulfid import InvalidChecksum
from gulfid.ae import emirates_id

try:
    emirates_id.validate("784-1980-1234567-9")
except InvalidChecksum:
    ...
```

`gulfid.identify(value)` returns the names of every type a value validates as:

```python
import gulfid

gulfid.identify("AE07 0331 2345 6789 0123 456")   # ['iban']
```

## Caveats

- Valid means well formed. It says nothing about whether the number was
  ever issued.
- Emirates ID: there is no public spec for the check digit. Luhn is what
  Microsoft Purview and most other validators use, but there are a few
  reports of real cards failing it. Use `checksum=False` to skip it.
- Emirates ID: the 4 digits after `784` are usually the birth year, not
  always.
- UAE TRN, Saudi VAT and Qatar ID have no public check digit, so only the
  layout is checked.

## Not included

- Phone numbers. Use [phonenumbers](https://github.com/daviddrysdale/python-phonenumbers).
- IBANs outside the GCC. Use [schwifty](https://github.com/mdomke/schwifty)
  or [python-stdnum](https://github.com/arthurdejong/python-stdnum).
- Bahrain CPR and Oman civil numbers. I couldn't find a public spec for
  either. PRs welcome if you have one.

## References

- Emirates ID: [Microsoft Purview](https://learn.microsoft.com/en-in/purview/sit-defn-uae-identity-card-number),
  [Gulf News on the year digits](https://gulfnews.com/amp/story/uae%2Fgovernment%2Fid-number-may-not-be-amended-eida-says-1.1654705),
  [cards failing Luhn](https://gist.github.com/geordee/e51d111426de675c0c0f8503c2003047)
- UAE TRN: [PINT AE rule IBR-132-AE](https://docs.peppol.eu/poac/ae/v1.0.3/pint-ae/trn-invoice/rule/ibr-132-ae)
- Saudi VAT: [Tally Solutions](https://tallysolutions.com/mena/saudi-vat/verify-vat-number-saudi-arabia/)
- Kuwait Civil ID: [django-localflavor](https://django-localflavor.readthedocs.io/en/stable/localflavor/kw/)
- Qatar ID: [Microsoft Purview](https://learn.microsoft.com/en-us/purview/sit-defn-qatari-id-card-number)
- IBAN: SWIFT IBAN registry, ISO 13616

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Don't put real ID numbers in issues,
PRs or tests.

## License

MIT
