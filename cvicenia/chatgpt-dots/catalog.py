import json
from pathlib import Path


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def total(rows):
    return sum(row['cena'] for row in rows)


def by_category(rows, category):
    return [row for row in rows if row['kategoria'] == category]
