# Woo CSV Doctor

An experimental, independent, read-only validator for WooCommerce product CSV exports. Not affiliated with WooCommerce.

## Usage
Requires Python 3.9+; no external dependencies.

```sh
python doctor.py sample.csv
python -m unittest -v
```

Checks duplicate non-empty SKUs, missing names, malformed rows, invalid or negative prices, and sale prices exceeding regular prices. Uses UTF-8 comma-separated CSV with English headers. Outputs JSON; exit codes: 0 clean, 1 issues, 2 input error. Does not modify the source file.

## Limitations
Not tested against live stores. Does not validate all WooCommerce fields, localized headers, or product relationships. Empty SKUs and prices may be valid and are not flagged. Do not publish private customer or store data.

## Contributing
Bug reports, anonymized examples and tests are welcome. Run the tests before submitting changes.

## License
MIT (see LICENSE).
