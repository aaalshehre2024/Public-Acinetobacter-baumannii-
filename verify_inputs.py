#!/usr/bin/env python3
"""Validate the frozen primary source exports without changing any files."""
import csv
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'raw_data'
with (ROOT / 'data_manifest.tsv').open(encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f, delimiter='\t'))
expected = {r['filename'] for r in rows}
found = {p.name for p in DATA.glob('*.tsv') if p.is_file()}
errors = []
if len(rows) != 83 or len(expected) != 83 or len({r['pds'] for r in rows}) != 83:
    errors.append('Manifest must describe 83 distinct versioned clusters and files.')
if expected != found:
    errors.append(f'Missing: {sorted(expected-found)}; unexpected: {sorted(found-expected)}')
record_total = 0
for r in rows:
    path = DATA / r['filename']
    if not path.is_file():
        continue
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != r['sha256']:
        errors.append(f'SHA-256 mismatch: {path.name}')
        continue
    # Exports use one physical header and one physical line per record.
    n = len(data.splitlines()) - 1
    expected_n = int(r['records'])
    if n != expected_n or expected_n <= 99:
        errors.append(f'Record-count / eligibility mismatch: {path.name}')
    if r['pds'] not in path.name:
        errors.append(f'Cluster accession mismatch in filename: {path.name}')
    record_total += n
if record_total != 40723:
    errors.append(f'Record total {record_total} != 40,723')
if errors:
    print('\n'.join(errors), file=sys.stderr)
    raise SystemExit(1)
print('PASS: 83 source exports; 40,723 records; all original SHA-256 checksums verified.')
