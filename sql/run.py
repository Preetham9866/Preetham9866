import csv
import sqlite3
from pathlib import Path

folder = Path(__file__).resolve().parent
db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE census (Day TEXT PRIMARY KEY, Hospital INTEGER, ICU INTEGER, Admissions7d INTEGER)')
with (folder.parent / 'data/us.csv').open() as source:
    db.executemany('INSERT INTO census VALUES (?,?,?,?)', (tuple(r.values()) for r in csv.DictReader(source)))
query = db.execute((folder / 'alerts.sql').read_text())
rows = query.fetchall()
assert len(rows) == 156
assert all((a * 5 >= b * 6) == (flag == 'Review') for _, a, b, _, flag in rows)
with (folder / 'weeks.csv').open('w', newline='') as out:
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow([c[0] for c in query.description])
    writer.writerows(rows)
print(sum(r[-1] == 'Review' for r in rows), max(rows, key=lambda r: r[3]))
