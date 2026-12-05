# Cleaned Data

## File
`Cryptoanalysis_Cleaned.xlsx` is built from `data/raw/Cryptoanalysis48.xlsx` by `scripts/clean_data.py`. Run `python scripts/clean_data.py` from the repository root to rebuild it.

## Sheets
| Sheet | Used for | Rows kept | Cleaning rule |
|---|---|---|---|
| `Summary` | Cleaning log | - | Rows before, kept and removed for each task, using live formulas |
| `Raw_Data` | Reference | 1,000 | Untouched copy of the original |
| `T1_Volume` | Task 1 | 1,000 | Name, price and volume present; price > 0 |
| `T2_Compare` | Task 2 | 997 | Required fields present; 3 duplicate names removed (higher rank kept) |
| `T3_Liquidity` | Task 3 | 1,000 | Price and 24h volume present |
| `T4_1hChange` | Task 4 | 964 | 1-hour change present |
| `T5_Under5` | Task 5 | 164 | Top 200 coins by rank, price ≤ $5, 1h/24h/7d changes present |
| `T6_LowBudget` | Task 6 | 953 | 1h, 24h and 7d changes all present |

## What was checked
- Blank values in the fields each task needs
- Prices of 0 or below, negative volumes and non-numeric values (none found)
- Duplicate coin `id` and `name` values

## Decisions
- **Zero-volume coins are kept.** They can't appear in a top-10 or top-5 list and are valid data.
- **Real values are kept.** Your sign assumptions for Tasks 4-6 (for example, "1h change is an increase") are applied in the dashboards, not here.
- **Task 5 sample:** "200 coins" is read as the top 200 by market-cap rank, then filtered to price ≤ $5.
- **Task 2 duplicates:** only the higher-ranked coin is kept for each repeated name, so name lookups return one result.

## Notes
- Row counts are for this snapshot. A new data pull will give different counts.
- Do not edit these sheets by hand. Change `scripts/clean_data.py` and re-run it, so the cleaning stays reproducible.
