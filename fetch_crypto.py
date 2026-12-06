import requests
import pandas as pd
from datetime import datetime, timezone

# 1. Fetch data from the CoinGecko API
url = "https://api.coingecko.com/api/v3/coins/markets"
params = {
    "vs_currency": "usd",
    "order": "market_cap_desc",
    "per_page": 50,
    "page": 1,
    "sparkline": "false"
}
response = requests.get(url, params=params)
data = response.json()

# 2. Convert JSON to a DataFrame
df = pd.DataFrame(data)

# 3. Keep only the columns we need
columns_to_keep = [
    'id', 'symbol', 'name', 'current_price', 'market_cap',
    'total_volume', 'price_change_percentage_24h'
]
df = df[columns_to_keep]
# Add a timestamp so we can verify the data is fresh

df['last_updated_utc'] = datetime.now(
    timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
# 4. Save to CSV
df.to_csv('crypto_prices.csv', index=False)

print(f"Successfully fetched data for {len(df)} coins.")
print(df.head())
