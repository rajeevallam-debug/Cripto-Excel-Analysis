# Power Query

## File
`coingecko_markets.pq` is a Power Query (M) script that pulls market data for the top 1,000 cryptocurrencies from the [CoinGecko API](https://www.coingecko.com/en/api) into Excel.

## What it does
- Calls the `/coins/markets` endpoint 4 times (250 coins per page, the API maximum), then combines the pages.
- Requests prices in USD, ordered by market cap.
- Asks for the 1-hour, 24-hour and 7-day price changes (`price_change_percentage=1h,24h,7d`).
- Waits 2 seconds before each call to reduce rate-limit errors.
- Sets the column data types and removes duplicate coins by `id`.

## How to use it
1. In Excel, go to **Data → Get Data → From Other Sources → Blank Query**.
2. Open **Advanced Editor**, delete the existing text and paste in the contents of `coingecko_markets.pq`.
3. Click **Done**, then **Close & Load**.
4. To refresh the data later, go to **Data → Refresh All**.

## Optional API key
CoinGecko offers a free Demo API key. To use one, put it between the quotes in this line of the script:

```
ApiKey = "",
```

**Never commit a real API key to GitHub.** Keep the key out of the file before you push it.

## Output columns
| Column | Description |
|---|---|
| `id`, `symbol`, `name` | Coin identifier, ticker and name |
| `current_price` | Price in USD |
| `market_cap`, `market_cap_rank` | Market capitalisation and its rank |
| `total_volume` | 24-hour trading volume |
| `high_24h`, `low_24h`, `price_change_24h` | 24-hour high, low and absolute change |
| `price_change_percentage_24h` | 24-hour % change |
| `circulating_supply`, `total_supply`, `max_supply` | Supply figures |
| `last_updated` | Snapshot time |
| `change_1h_pct` | 1-hour % change (renamed from `price_change_percentage_1h_in_currency`) |
| `change_24h_pct` | 24-hour % change (renamed from `price_change_percentage_24h_in_currency`) |
| `change_7d_pct` | 7-day % change (renamed from `price_change_percentage_7d_in_currency`) |

Full definitions are in `docs/data_dictionary.md`.

## Troubleshooting
| Problem | Fix |
|---|---|
| **HTTP 429 (too many requests)** | Wait a minute and refresh. Adding a free Demo API key helps. |
| **Privacy level or "Formula.Firewall" prompt** | Click **Continue** and set the privacy level to **Public**. |
| **A column is missing after refresh** | CoinGecko may have renamed a field. Check the API documentation and update the `Cols` list in the script. |
| **Fewer than 1,000 rows** | One page may have failed. Refresh again, or check your connection and rate limit. |

## Notes
- Each refresh gives a new snapshot, so prices, volumes and row counts will differ from the files in `data/`.
- Some coins have blank 1h, 24h or 7d changes. `scripts/clean_data.py` handles these.
- Check CoinGecko's current API terms and limits, as free-tier rules can change.
