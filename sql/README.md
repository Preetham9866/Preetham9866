# Which weeks warranted a surge review?

A weekly operations meeting needs a short list of sudden increases. [The SQL](alerts.sql) selects Sundays before applying LAG so each Monday–Sunday window is compared with the preceding full week. The first Sunday supplies a baseline spanning December 2020 and January 2021. Zero denominators are excluded. The flag uses unrounded growth.

**Result** — [Nine of 156 comparisons](weeks.csv) reached 20% growth. In the week ending January 2, 2022, admissions rose from 64,092 to 105,297, up 41,205 or 64.29%. A flag prompts a check of reporting backlogs and local admissions before escalating to staffing review.

**Interview walkthrough** — “The main risk was double counting. Each record already contained seven days of admissions. Summing seven rows would count most admissions repeatedly. I selected one day per week and compared consecutive totals using LAG. I chose 20% as an illustrative review threshold. To tune it, I’d compare alerts with actual local capacity incidents and measure missed surges and false alarms.”

Run `python sql/run.py` from the root. It loads the CSV into SQLite, executes the query and independently checks every flag using integer arithmetic.
