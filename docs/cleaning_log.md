# Cleaning log

Source: `data/raw/Cryptoanalysis48.xlsx` (1,000 coins).

| Sheet | Rows kept | Rule |
|---|---|---|
| T1_Volume | 1,000 | Name, price, volume present; price > 0 |
| T2_Compare | 997 | Required fields present; 3 duplicate names removed (higher rank kept) |
| T3_Liquidity | 1,000 | Price and volume present |
| T4_1hChange | 964 | 1h change present |
| T5_Under5 | 164 | Top 200 by rank, price <= $5, 1h/24h/7d present |
| T6_LowBudget | 953 | 1h, 24h and 7d changes present |

- No prices <= 0, negative volumes or non-numeric values were found.
- 95 zero-volume coins are kept (they cannot reach a top-N list).
- Blanks in raw data: 36 (1h), 46 (24h), 3 (7d).
