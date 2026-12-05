# Screenshots

Images of the finished dashboards, one folder per task. The main README links to these.

## Folders
| Folder | Task | What to capture |
|---|---|---|
| `task1/` | Time-based visibility | Chart shown during working hours, and the "Please open in working hours (9 am to 5 pm)." message outside them |
| `task2/` | Coin comparison | Two coins entered, the comparison table, the three KPIs, and a validation error message |
| `task3/` | Liquidity pie chart | Pie chart with each slicer selection ($0-$50 and above $50) |
| `task4/` | Price change comparison | Top 10 chart and symbol/price-change table with each slicer selection |
| `task5/` | Historical insights | The 7-day vs 24-hour chart for the top 10 coins |
| `task6/` | Low-budget KPIs | The five KPIs with each of the five price-range slicer selections |

## Naming
Use lowercase names with hyphens and no spaces, and say what the image shows:

```
task1/chart-visible-working-hours.png
task1/message-outside-working-hours.png
task2/comparison-table-and-kpis.png
task2/validation-error.png
task3/pie-chart-0-50.png
task3/pie-chart-above-50.png
task6/kpis-range-0-05.png
```

## Guidelines
- Use **PNG** format.
- Capture the whole dashboard, with no browser or Excel menus around it.
- Show **every slicer state** for the tasks that have slicers, so the dynamic behaviour is clear.
- Keep each image under about 1 MB. Crop it or reduce the zoom if it is larger.
- Make sure no personal information, file paths or API keys appear in the image.
- Take the screenshots at the same zoom level and window size so they look consistent.

## Using them in the README
Link an image with a relative path:

```markdown
![Task 3 pie chart, $0-$50](screenshots/task3/pie-chart-0-50.png)
```

In the `tasks/` layout, the path is `tasks/task3_liquidity_pie/screenshots/pie-chart-0-50.png`.

## Notes
- The folders hold only `.gitkeep` files until the dashboards are finished.
- Screenshots show data from one CoinGecko snapshot, so the numbers will differ if you refresh the data.
