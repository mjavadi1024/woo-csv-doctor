"""Read-only WooCommerce CSV validator."""
import argparse
import csv
import json
from decimal import Decimal, InvalidOperation

def validate(path):
    issues = []
    seen = set()
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or not {"SKU", "Name"}.issubset(reader.fieldnames):
            return [{"row": 1, "issue": "Missing SKU or Name column"}]
        for n, row in enumerate(reader, 2):
            def add(message):
                issues.append({"row": n, "issue": message})
            if None in row or any(v is None for v in row.values()):
                add("Malformed row")
                continue
            sku = row["SKU"].strip()
            if sku and sku in seen:
                add("Duplicate SKU: " + sku)
            if sku:
                seen.add(sku)
            if not row["Name"].strip():
                add("Empty product name")
            prices = {}
            for key in ("Regular price", "Sale price"):
                raw = row.get(key, "").strip()
                if raw:
                    try:
                        value = Decimal(raw)
                        if not value.is_finite() or value < 0:
                            raise InvalidOperation
                        prices[key] = value
                    except InvalidOperation:
                        add("Invalid " + key)
            if len(prices) == 2 and prices["Sale price"] > prices["Regular price"]:
                add("Sale price exceeds regular price")
    return issues

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        issues = validate(args.csv_file)
    except (OSError, UnicodeError, csv.Error) as exc:
        parser.exit(2, str(exc) + "\n")
    print(json.dumps(issues, ensure_ascii=False, indent=2))
    return int(bool(issues))

if __name__ == "__main__":
    raise SystemExit(main())
