"""Offline pallet replenishment by warehouse."""
import argparse
import csv
import sys
from math import ceil
from fractions import Fraction

FIELDS = 'warehouse sku on_hand committed incoming cases_per_pallet month1 month2 month3'.split()


def plan(row, days=30):
    site, sku = (row[k].strip() for k in FIELDS[:2])
    values = [int(row[k]) for k in FIELDS[2:]]
    stock, reserved, inbound, size, *sales = values
    if not site or not sku or min(values) < 0 or size == 0 or days <= 0:
        raise ValueError('check identifiers, quantities, pallet size and days')
    available = stock - reserved + inbound
    target = ceil(Fraction(sum(sales) * days, 90))
    shortage = max(0, target - available)
    pallets = (shortage + size - 1) // size
    return [site, sku, f'{sum(sales)/3:.2f}', available, target, shortage, pallets, pallets * size]


def load(stream, days):
    reader = csv.DictReader(stream)
    if sorted(reader.fieldnames or []) != sorted(FIELDS):
        raise ValueError('expected columns ' + ','.join(FIELDS))
    seen = set()
    results = []
    for row in reader:
        if None in row or None in row.values():
            raise ValueError(f'line {reader.line_num} has missing or extra fields')
        try:
            result = plan(row, days)
        except ValueError as exc:
            raise ValueError(f'line {reader.line_num} – {exc}') from exc
        key = tuple(result[:2])
        if key in seen:
            raise ValueError(f'duplicate warehouse and SKU on line {reader.line_num}')
        seen.add(key)
        results.append(result)
    if not results:
        raise ValueError('no inventory rows')
    return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input')
    parser.add_argument('--days', type=int, default=30)
    args = parser.parse_args()
    try:
        with open(args.input, encoding='utf-8-sig', newline='') as stream:
            rows = load(stream, args.days)
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow('warehouse sku monthly_avg net_cases target_cases short_cases pallets order_cases'.split())
    for row in rows:
        for i in (0, 1):
            if row[i].startswith(('=', '+', '-', '@')):
                row[i] = "'" + row[i]
        writer.writerow(row)
