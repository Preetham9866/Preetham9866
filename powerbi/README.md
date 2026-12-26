# How did ICU demand change relative to hospital demand?

A leadership team wants to distinguish changes in patient volume from changes in the share of hospital days spent in intensive care.

## Build the report in Power BI Desktop

1. Download the repository. Choose **Get data → Blank query → Advanced Editor**. Paste [Census.pq](Census.pq), update the local CSV path, name the query **Census**, then Close & Apply.
2. Use **New measure** once per expression in [Measures.dax](Measures.dax), in order. Format ICU share as a percentage with one decimal and Peak ICU date as a date. Set Year to Don't summarize.
3. Import [Theme.json](Theme.json) under View → Themes. Add a Year slicer. Place Average daily hospital, Peak ICU, Peak ICU date and ICU share on cards.
4. Plot ICU share against Month on a line chart using the date field without its hierarchy. Add a matrix with Year on rows and both patient-day measures and ICU share as values. Confirm the slicer filters all visuals.
5. Check the matrix against these independently calculated results, then save the report as a PBIX file.

| Year | ICU share |
|---|---:|
| 2021 | 25.9% |
| 2022 | 15.2% |
| 2023 | 12.5% |

**Interview walkthrough** — “I divided total ICU patient-days by total hospital patient-days in the selected period. This gives busier days more weight. The share fell by 13.4 percentage points across the three years. I’d show absolute ICU demand alongside the share because a smaller share can still mean many patients. These figures cannot tell us what caused the change or how many staffed beds were available.”

This folder supplies editable report components. It has no prebuilt PBIX. The source is the [OWID extract](../data).
