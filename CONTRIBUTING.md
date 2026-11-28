# Contributing to gulfid

Thanks for helping. Most contributions are one of two things: a new
identifier, or a correction to an existing rule.

## Set up

```
git clone https://github.com/thechamps06-code/gulfid.git
cd gulfid
python -m venv .venv
.venv\Scripts\activate        # on macOS or Linux: source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

`pytest` also runs the examples in the docstrings, so keep them correct.

## Adding an identifier

1. Create `src/gulfid/<country>/<name>.py`, where `<country>` is the
   lower-case ISO 3166-1 alpha-2 code (`ae`, `sa`, `kw`, `qa`, `bh`, `om`).
2. Expose the common API: `compact`, `validate`, `is_valid` and `format`.
   Add `calc_check_digit` when there is a check digit, and `parse` or a
   similar helper when the number encodes something useful.
3. Start the module with a docstring that explains the layout, says plainly
   what is and is not verified, and has a few doctest examples.
4. Import it in the country's `__init__.py` and register it in `VALIDATORS`
   in `src/gulfid/__init__.py`.
5. Add tests for valid numbers, each kind of failure, and separators.
6. Add a row to the table in `README.md` and a link under Sources.

`src/gulfid/kw/civil_id.py` is a good module to copy from.

## Rules for the rules

- **Cite a public source** for every rule: an official specification, a
  government page, or a well-maintained implementation. Link it in the pull
  request and in the README.
- **Do not guess a checksum.** If the algorithm is not public, check the
  layout only and say so in the docstring. Rejecting a genuine number is a
  worse bug than accepting a typo.
- **Use synthetic test data only.** Never commit, paste or attach a real
  person's ID number, including your own. Build examples by picking the
  digits yourself and computing the check digit.
- **No dependencies.** The package uses the standard library only.

## Reporting a wrong result

Open an issue describing the identifier type and which rule misfired. Do not
include the real number. Describe it instead, for example "a genuine Kuwait
Civil ID starting with 3 and a birth date in 2004 is rejected as an invalid
checksum".
