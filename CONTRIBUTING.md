# Contributing

Thanks for your interest in improving `bitaqa` (بطاقة)!

## Ground rules

- Keep Arabic shaping/RTL correct — any rendering change must be checked
  against the sample cards in `samples/` (offer, quote, story) and the
  before/after comparison image.
- The bundled Cairo font is under the SIL Open Font License; if you add or
  replace a font, include its license file and make sure it supports Arabic.
- Keep the public API small: `make_card()` and the `bitaqa` CLI.

## Development setup

```bash
git clone https://github.com/baselprof2020/bitaqa.git
cd bitaqa
python -m venv .venv && source .venv/bin/activate
pip install -e .
pip install pytest
```

Note: correct Arabic shaping needs Pillow built with libraqm/HarfBuzz
support (the standard PyPI wheels include it).

## Running the tests

```bash
pytest
```

Please make sure the full suite passes before opening a pull request, and
add tests for any behavior you change. New themes or sizes should come with
a generated sample image.

## Pull requests

1. Fork the repo and create a feature branch.
2. Make your change, with tests and doc updates where relevant.
3. Describe *what* changed and *why* in the pull request description.

By contributing, you agree that your contributions are licensed under
the project's MIT license.
