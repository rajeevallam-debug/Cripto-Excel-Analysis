# Crypto Excel Dashboard

Six Excel dashboard tasks built on live CoinGecko data (top 1,000 coins): time-based visibility with VBA, coin comparison with validation, liquidity pie chart, price-change comparisons, historical change insights, and a low-budget investment KPI dashboard.

## Repository structure

```
crypto-excel-dashboard/
├── README.md                 Overview, folder map, workflow, task status table
├── requirements.txt          pandas, openpyxl
├── .gitignore                Ignores Excel temp files, .env, caches
├── data/
│   ├── raw/                  Cryptoanalysis48.xlsx (original, untouched)
│   └── cleaned/              Cryptoanalysis_Cleaned.xlsx
├── powerquery/               coingecko_markets.pq (CoinGecko query with 7-day change)
├── scripts/                  clean_data.py (rebuilds the cleaned workbook)
├── vba/                      Task 1 macro modules (.bas)
├── dashboards/               The six finished dashboards
├── docs/
│   ├── data_dictionary.md
│   ├── cleaning_log.md
│   └── tasks/                task1.md to task6.md (requirements for each task)
└── screenshots/              task1 to task6 folders for dashboard images
```

## Workflow

1. **Get data** - paste `powerquery/coingecko_markets.pq` into Excel (Data > Get Data > Blank Query > Advanced Editor), or use `data/raw/Cryptoanalysis48.xlsx`.
2. **Clean** - `pip install -r requirements.txt`, then `python scripts/clean_data.py` writes `data/cleaned/Cryptoanalysis_Cleaned.xlsx`.
3. **Build** - create dashboards from the cleaned sheets and save them in `dashboards/`. Task 1 must be `.xlsm`; export its VBA modules to `vba/`.
4. **Document** - add screenshots to `screenshots/taskN/` and tick the status table below.

## Task status

| # | Task | Cleaned sheet | Dashboard |
|---|------|---------------|-----------|
| 1 | Time-based visibility & top-10 volume chart | `T1_Volume` | [ ] |
| 2 | Two-coin comparison dashboard | `T2_Compare` | [ ] |
| 3 | Top-5 liquidity pie chart + price slicer | `T3_Liquidity` | [ ] |
| 4 | Price change comparison + slicer | `T4_1hChange` | [ ] |
| 5 | Historical price change insights ($0-5) | `T5_Under5` | [ ] |
| 6 | Low-budget investment KPI dashboard | `T6_LowBudget` | [ ] |

## Notes

- Data is a CoinGecko snapshot; values change on every refresh.
- Sign assumptions in Tasks 4-6 are applied in the dashboards, not in the cleaned data.
- Never commit a real CoinGecko API key.
