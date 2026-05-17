import requests
import pandas as pd
import sqlite3

# Extract
url = "https://open.er-api.com/v6/latest/USD"

response = requests.get(url)
data = response.json()

# Convert to dataframe
df = pd.DataFrame([{
    "base_currency": data["base_code"],
    "inr_rate": data["rates"]["INR"],
    "eur_rate": data["rates"]["EUR"]
}])

# Transform
df["inr_rate"] = round(df["inr_rate"], 2)

# Load into SQLite
conn = sqlite3.connect("currency_data.db")

df.to_sql(
    "exchange_rates",
    conn,
    if_exists="append",
    index=False
)

conn.close()

print("ETL Completed ✅")