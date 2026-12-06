# Live Crypto Market Tracker

**Tools:** Python (requests, pandas), GitHub, Google Sheets, Looker Studio
**Data Source:** CoinGecko API (live, free, no key required)

## What This Project Demonstrates
This is not a static dashboard. It is a fully automated, browser-only data pipeline that updates itself. It proves I can:
- Fetch live data from a public API using Python
- Push that data to GitHub automatically
- Use Google Sheets to pull the CSV via `IMPORTDATA` (auto-refreshes hourly)
- Connect Google Sheets to Looker Studio for a live, shareable dashboard

## The Pipeline
1. `fetch_crypto.py` calls the CoinGecko API and saves the top 50 cryptocurrencies (by market cap) as `crypto_prices.csv`.
2. The CSV is committed to this GitHub repository.
3. A Google Sheet uses `=IMPORTDATA("https://raw.githubusercontent.com/1-dara/live-crypto-data/main/crypto_prices.csv")` to pull the data. Google Sheets refreshes this roughly every hour.
4. Looker Studio connects to the Google Sheet and displays the live dashboard.

## The Dashboard
[View the Live Dashboard](https://datastudio.google.com/reporting/7b5d0a99-a515-46ff-a67c-d84b32fc3967)

The dashboard shows:
- **KPI Scorecard:** Total market capitalization across the top 50 coins.
- **Market Cap Bar Chart:** Bitcoin dominates at over $1 trillion, followed by Ethereum, Tether, and others.
- **Price Change Bar Chart:** 24-hour price movement. Most coins are negative (red), indicating a broad market downturn at the time of the snapshot.
- **Data Table:** Full details for all 50 coins.

## Key Insight
The data shows that despite the broader market being in negative territory (most coins down 5–11% in 24 hours), Bitcoin remains the dominant asset by market cap. The "Others" aggregation in the price change chart highlights that the smaller altcoins are being hit hardest.

## How to Replicate
1. Run `fetch_crypto.py` locally to generate the CSV.
2. Push the CSV to a public GitHub repository.
3. Create a Google Sheet with the `IMPORTDATA` formula pointing to the raw GitHub URL.
4. Connect Looker Studio to the Google Sheet.
5. Publish and share.

The data refreshes automatically via GitHub Actions (`.github/workflows/update-crypto.yml`), which runs `fetch_crypto.py` every hour and commits the updated CSV back to the repo. The `last_updated_utc` column in the CSV confirms data freshness at a glance.

## Data Pipeline
Python (CoinGecko API) → GitHub CSV → Google Sheets (`IMPORTDATA`) → Looker Studio dashboard. Refreshes hourly without manual intervention.

## Limitations
Tableau Public cannot read a live URL, so Looker Studio was chosen for the auto-refreshing capability. The refresh rate is limited by Google Sheets (~hourly), not real-time.