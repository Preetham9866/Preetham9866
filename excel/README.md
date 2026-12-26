# When was hospital demand highest?

A planning team wants historical reference points for general hospital and intensive care demand. Open [Demand.xlsx](Demand.xlsx) and compare the two peak columns. The Daily sheet contains all 1,095 observations in date order. The Demand sheet uses AVERAGE and MAX on each calendar month. The bars highlight large hospital peaks.

**Finding** — Hospital census reached 154,497 on January 19, 2022. ICU census reached 28,891 on January 12, 2021. Filter Daily by either value to verify the dates. The January 2022 hospital peak included a reported ICU count of 26,458 that day.

**Interview walkthrough** — “I wanted to know whether the busiest hospital day was also the busiest ICU day. I summarized daily counts by month and checked the peak dates against the underlying rows. The peaks were a year apart, so I’d ask planners to review ICU and overall demand separately. To estimate a local shortage, I’d also need local staffed beds and non-COVID demand.”

The workbook uses fixed date ranges. Restore ascending Day order after sorting or rebuild with [build.py](build.py). Never add the two peak columns together.
