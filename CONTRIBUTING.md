# Contributing

## Setup

```
git clone https://github.com/thechamps06-code/gulfid.git
cd gulfid
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

`pytest` runs the docstring examples too.

## Adding an identifier

1. Add `src/gulfid/<country>/<name>.py`. `<country>` is the lower-case ISO
   3166-1 alpha-2 code (`ae`, `sa`, `kw`, `qa`, `bh`, `om`).
2. Implement `compact`, `validate`, `is_valid` and `format`. Add
   `calc_check_digit` if there is a check digit.
3. Write a module docstring covering the layout and what is and isn't
   checked, with a couple of doctests.
4. Import it in the country `__init__.py` and add it to `VALIDATORS` in
   `src/gulfid/__init__.py`.
5. Add tests: valid numbers, each failure case, separators.
6. Add a row to the README table and a link under References.

`src/gulfid/kw/civil_id.py` is a good one to copy.

## Ground rules

- Link a public source for every rule (official spec, government page, or a
  well-maintained implementation).
- Don't guess checksums. If the algorithm isn't public, check the layout
  only and say so in the docstring. Rejecting a real number is worse than
  accepting a typo.
- Synthetic test data only. No real ID numbers anywhere, including your own.
  Pick the digits and compute the check digit.
- No runtime dependencies.

## Bug reports

Say which identifier and which rule misfired. Don't paste the real number,
describe it instead (e.g. "Kuwait Civil ID, starts with 3, born 2004,
rejected with InvalidChecksum").
