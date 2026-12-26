"""Run from repository root with the OWID hospitalization CSV as argument."""
import csv
import sys
from datetime import date, timedelta

fields = ['Daily hospital occupancy', 'Daily ICU occupancy', 'Weekly new hospital admissions']
days = {}
with open(sys.argv[1], encoding='utf8') as source:
    for row in csv.DictReader(source):
        day, metric = row['date'], row['indicator']
        if row['iso_code'] != 'USA' or not '2021-01-01' <= day <= '2023-12-31' or metric not in fields:
            continue
        value = float(row['value'])
        assert value.is_integer() and value >= 0
        record = days.setdefault(day, {})
        assert metric not in record
        record[metric] = int(value)

rows = []
for i in range(1095):
    day = (date(2021, 1, 1) + timedelta(days=i)).isoformat()
    hospital, icu, admissions = (days[day][key] for key in fields)
    assert 0 < icu <= hospital and admissions > 0
    rows.append([day, hospital, icu, admissions])
with open('data/us.csv', 'w', newline='') as target:
    writer = csv.writer(target, lineterminator='\n')
    writer.writerow(['Day', 'Hospital', 'ICU', 'Admissions7d'])
    writer.writerows(rows)
