"""Rolling seven-day forecasts for every target date in 2023."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as dates

folder = Path(__file__).resolve().parent
data = pd.read_csv(folder.parent / 'data/us.csv', index_col='Day', parse_dates=True)
assert data.index.equals(pd.date_range('2021-01-01', '2023-12-31'))
y = data.Hospital
results = pd.DataFrame({'Actual': y, 'Persistence': y.shift(7),
                        'Trend': (2*y.shift(7) - y.shift(14)).clip(lower=0)}).loc['2023'].astype(int)
assert len(results) == 365
errors = results[['Persistence', 'Trend']].sub(results.Actual, axis=0).abs()
print(errors.mean(), errors.max())
results.to_csv(folder / 'predictions.csv')
fig, ax = plt.subplots(figsize=(11, 4), layout='constrained')
for series, color in [('Actual', '#102e49'), ('Trend', '#008779')]:
    ax.plot(results.index, results[series], label=series, color=color, lw=2,
            linestyle='-' if series == 'Actual' else '--')
ax.set(title='US COVID-19 hospital census   /   2023  •  seven-day forecast', ylabel='Patients')
ax.xaxis.set_major_formatter(dates.DateFormatter('%b'))
ax.set_xlim(results.index.min(), results.index.max())
ax.grid(axis='y', alpha=.2)
ax.spines[['right', 'top']].set_visible(False)
ax.legend(frameon=False)
fig.savefig(folder / 'forecast.png', dpi=140)
