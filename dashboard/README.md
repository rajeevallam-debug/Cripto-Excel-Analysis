# Dashboards

The finished Excel dashboards, one file per task. Each is built from its cleaned sheet in `data/cleaned/Cryptoanalysis_Cleaned.xlsx`.

## Files
| File | Task | Data sheet | Main features |
|---|---|---|---|
| `Task1_TimeVisibility.xlsm` | 1. Time-based visibility | `T1_Volume` | Top 10 coins by 24h volume (names starting with a vowel, B, C or D); chart visible 9 AM-5 PM only; VBA refresh |
| `Task2_CoinComparison.xlsx` | 2. Coin comparison | `T2_Compare` | Two coin inputs, details table, 3 KPIs (volume, market cap, circulating supply difference), data validation |
| `Task3_LiquidityPie.xlsx` | 3. Liquidity analysis | `T3_Liquidity` | Pie chart of top 5 coins by volume plus "Others"; price slicer ($0-$50, above $50) |
| `Task4_PriceChange.xlsx` | 4. Price change comparison | `T4_1hChange` | Top 10 chart and symbol/price-change table; slicer (up to $10, $10 and above) |
| `Task5_HistoricalInsights.xlsx` | 5. Historical insights | `T5_Under5` | 7-day vs 24-hour chart for the top 10 coins by 1h change, priced $0-$5 |
| `Task6_LowBudget.xlsx` | 6. Low-budget investment | `T6_LowBudget` | 5 KPIs and a five-range price slicer showing the coin with the lowest average downfall |

*Files will appear here as each dashboard is finished.*

## Requirements
- **Desktop Excel** (Windows or Mac). Slicers and VBA don't work fully in Excel for the web.
- **Task 1 must be `.xlsm`.** Click **Enable Content** when Excel shows the macro warning.
- Excel 2016 or later. `XLOOKUP` needs Excel 365 or 2021, so Task 2 uses `INDEX/MATCH` as the safe option.

## How to use
1. Open the file for the task you want.
2. Use the slicers and input cells on the dashboard sheet. Charts and KPIs update automatically.
3. To refresh with new data, replace the data table with a new pull from `powerquery/coingecko_markets.pq`, then choose **Data → Refresh All**.

## Assumptions used in the dashboards
- Tasks 4-6 apply your sign assumptions (for example, 1h change counts as an increase) inside the dashboard. The cleaned data keeps the real values.
- Task 6 price ranges exclude the lower bound so no coin is counted twice.
- Task 5 uses the top 200 coins by rank, then keeps those priced at $5 or less.

## Notes
- Numbers come from one CoinGecko snapshot, so they change when you refresh.
- Keep each dashboard sheet separate from its data sheet, so you can refresh the data without breaking charts and slicers.
- Check the file size before committing. GitHub rejects single files over 100 MB, and these should be far smaller.
- Screenshots of each dashboard are in `screenshots/`.
