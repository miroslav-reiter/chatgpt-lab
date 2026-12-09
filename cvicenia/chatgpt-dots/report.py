import csv
from pathlib import Path


def load(path):
    with Path(path).open(encoding='utf-8', newline='') as source:
        return list(csv.DictReader(source))


def status_label(raw):
    return 'uhradená' if raw == 'uhradená' else 'neuhradená'


def total(rows):
    return sum(float(row['faktura_eur']) for row in rows)
