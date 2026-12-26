from pathlib import Path
import pandas as pd
import xlsxwriter

folder = Path(__file__).resolve().parent
data = pd.read_csv(folder.parent / 'data/us.csv')
book = xlsxwriter.Workbook(folder / 'Demand.xlsx')
view = book.add_worksheet('Demand')
raw = book.add_worksheet('Daily')
raw.add_table(0, 0, len(data), 3, {'columns': [{'header': c} for c in data], 'data': data.values.tolist()})
raw.set_column('A:D', 18)
raw.freeze_panes(1, 1)
header = book.add_format({'bold': True, 'bg_color': '#123350', 'font_color': 'white', 'valign': 'vcenter'})
number = book.add_format({'num_format': '#,##0'})
view.hide_gridlines(2)
view.set_column('A:D', 19)
view.set_row(0, 32)
view.merge_range('A1:D1', 'US   /   COVID-19 hospital demand     •     2021–23', header)
view.write_row('A3', ['Month', 'Mean hospital', 'Peak hospital', 'Peak ICU'], header)
view.freeze_panes(3, 1)
for i, (month, group) in enumerate(data.groupby(data.Day.str[:7]), 3):
    view.write(i, 0, month)
    for j, (fn, column, values) in enumerate([('AVERAGE', 'B', group.Hospital),
                                              ('MAX', 'B', group.Hospital),
                                              ('MAX', 'C', group.ICU)], 1):
        ref = f'Daily!{column}{group.index.min()+2}:{column}{group.index.max()+2}'
        view.write_formula(i, j, f'={fn}({ref})', number, float(values.mean() if j == 1 else values.max()))
view.conditional_format('C4:C39', {'type': 'data_bar', 'bar_color': '#70d4c1'})
chart = book.add_chart({'type': 'line'})
for col, color in [('C', '#123350'), ('D', '#008779')]:
    chart.add_series({'name': f'=Demand!${col}$3', 'categories': '=Demand!$A$4:$A$39',
                      'values': f'=Demand!${col}$4:${col}$39', 'line': {'color': color}})
chart.set_title({'name': 'Monthly peaks  /  patients'})
chart.set_x_axis({'interval_unit': 4})
chart.set_legend({'position': 'bottom'})
view.insert_chart('F3', chart, {'x_scale': 1.35})
view.write('F21', 'Source • Our World in Data   |   Monthly peaks can fall on different days.')
book.close()
