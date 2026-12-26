# Healthcare analytics in one minute

**Healthcare Data Analyst | Excel • SQL • Python • Power BI | Hospital Operations | Data Visualization | Predictive Analytics | Healthcare Analytics**

I explored a question hospital planners face every week. How can we spot rising demand early enough to prepare? I used 1,095 days of [U.S. COVID-19 data from Our World in Data](data/) to compare peak demand, flag sudden increases in admissions and test a seven-day forecast. The most useful lesson was that a forecast can improve on average while making a bigger mistake on its worst day.

## Four project walkthroughs

### [Excel · When did demand peak?](excel/)

I used monthly averages and maximums to compare hospital and intensive care demand. Hospital census peaked at 154,497 on January 19, 2022. The ICU peak of 28,891 occurred a year earlier, on January 12, 2021. I’d plan for the two peaks separately and check local staffed-bed counts before estimating shortages.

### [SQL · Which weeks deserved a closer look?](sql/)

Each daily record already covered seven days of admissions. I selected Sundays before using LAG to compare consecutive weeks, avoiding double counting. Nine of 156 comparisons showed growth of at least 20%. I’d check for reporting delays before acting on an alert and test the threshold against local capacity incidents.

### [Python · Could we forecast next week’s census?](python/)

I compared carrying today’s count forward with extending the latest weekly change. Across 365 target dates in 2023, the trend forecast reduced mean absolute error from about 1,369 to 829 patients, a 39.5% improvement. Its largest error rose from 6,508 to 10,056. I’d investigate large disagreements between the forecasts before using them in staffing discussions.

### [Power BI · How did intensive care demand change?](powerbi/)

I designed a report using Power Query and DAX. Dividing total ICU patient-days by total hospital patient-days gives busier days more weight. The ICU share fell from 25.9% in 2021 to 12.5% in 2023. I’d show the actual counts alongside that percentage to help planners see the workload. The repository includes the query, measures, theme and report layout instructions. Assembly and testing in Power BI Desktop remain open.

## What impact can I claim?

These are historical national findings. The 39.5% improvement measures forecast error in a backtest. Measuring effects on staffing costs, waiting times or patient outcomes would require a local implementation and follow-up data.
