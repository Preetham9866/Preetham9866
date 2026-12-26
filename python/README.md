# Can a recent trend improve next week’s forecast?

A planning team needs a simple seven-day outlook. [The script](forecast.py) makes one forecast for each target day in 2023 using only earlier dates. For target day t, persistence repeats the count at t−7. The trend forecast adds the change from t−14 to t−7 to that count, with a floor of zero. December 2022 provides the initial history.

![Forecast compared with observed census](forecast.png)

| 365 target days | Mean absolute error in patients | Largest absolute error |
|---|---:|---:|
| Persistence | 1,369 | 6,508 |
| Trend | 829 | 10,056 |

**Interview walkthrough** — “I tested whether extending the latest weekly change was better than assuming demand would stay flat. I averaged the absolute differences between forecasts and actual counts so overestimates and underestimates couldn’t cancel. The trend method reduced average error by 39.5%, but the largest miss exceeded 10,000 patients nationally. I’d use it as a second estimate and investigate when the two methods disagree.”

[Inspect each prediction](predictions.csv). These historical records may include revisions unavailable on the forecast date. Before operational use, repeat the test with local data as originally reported, including delays, and assess underprediction separately.
