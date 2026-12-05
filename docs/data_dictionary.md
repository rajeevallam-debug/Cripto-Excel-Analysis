# Data dictionary

| Column | Description |
|---|---|
| id | CoinGecko coin identifier (unique) |
| symbol | Ticker symbol (not unique) |
| name | Coin name |
| current_price | Price in USD |
| market_cap | Market capitalisation, USD |
| market_cap_rank | Rank by market cap |
| total_volume | 24-hour trading volume, USD |
| high_24h / low_24h | 24-hour high / low price |
| price_change_24h | 24-hour absolute price change |
| price_change_percentage_24h | 24-hour % change (same measure as change_24h_pct) |
| circulating_supply / total_supply / max_supply | Coin supply figures (max_supply often blank) |
| last_updated | Timestamp of the CoinGecko snapshot |
| change_1h_pct / change_24h_pct / change_7d_pct | % price change over 1 hour / 24 hours / 7 days |
