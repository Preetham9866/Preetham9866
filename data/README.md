# Data and reproducibility

[Our World in Data](https://github.com/owid/covid-19-data/tree/master/public/data/hospitalizations) publishes the [source CSV](https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/hospitalizations/covid-hospitalizations.csv) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The included us.csv filters USA for three full calendar years and pivots three absolute counts into one row per date. No missing days were filled. The source download used here had SHA-256 `80a748becac1114a5cfe8836078e7a98602586cce303f8c32ac1d06fb7140285`.

| Field | Meaning |
|---|---|
| Day | Reporting date, YYYY-MM-DD |
| Hospital | Daily hospital occupancy, patients with COVID-19 |
| ICU | Daily ICU occupancy, patients with COVID-19 |
| Admissions7d | New COVID-19 hospital admissions on this day and the preceding six days |

Counts describe people in care on a day. Adding daily counts estimates patient-days and can count the same person many times. Adjacent admissions windows overlap. Reporting practices may change over time.

Run from the repository root with Python 3.11+ in a virtual environment. The included data works offline once dependencies are installed.

```sh
python -m pip install pandas==2.2.3 matplotlib==3.10.8 XlsxWriter==3.2.9
python sql/run.py
python python/forecast.py
python excel/build.py
```

To repeat extraction, download the linked CSV and run `python extract.py /path/to/covid-hospitalizations.csv` before rebuilding. This overwrites us.csv. The script checks dates, duplicate observations, integer counts and ICU bounds. A revised source could change the results. Power BI instructions are in [the report folder](../powerbi).
