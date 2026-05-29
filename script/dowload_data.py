import pandas as pd
import requests
import os

# =========================
# API URLs
# =========================

url1 = (
    "https://cckpapi.worldbank.org/api/v1/"
    "era5-x0.25_timeseries_tasmax,tas,pr_"
    "timeseries_monthly_1950-2024_mean_historical_era5_x0.25_mean/"
    "global_countries?_format=json"
)

url2 = (
    "https://cckpapi.worldbank.org/api/v1/"
    "era5-x0.25_timeseries_tasmin,hd40,hurs_"
    "timeseries_monthly_1950-2024_mean_historical_era5_x0.25_mean/"
    "global_countries?_format=json"
)

url3 = (
    "https://cckpapi.worldbank.org/api/v1/"
    "era5-x0.25_timeseries_cdd,cwd_"
    "timeseries_monthly_1950-2024_mean_historical_era5_x0.25_mean/"
    "global_countries?_format=json"
)

# =========================
# Fetch API data
# =========================

response1 = requests.get(url1)
response1.raise_for_status()

response2 = requests.get(url2)
response2.raise_for_status()

response3 = requests.get(url3)
response3.raise_for_status()

# Convert to dictionaries
data1 = response1.json()["data"]
data2 = response2.json()["data"]
data3 = response3.json()["data"]

# =========================
# Extract variables
# =========================

# First API
pr_data = data1["pr"]
tas_data = data1["tas"]
tasmax_data = data1["tasmax"]

# Second API
tasmin_data = data2["tasmin"]
hd40_data = data2["hd40"]
hurs_data = data2["hurs"]

# Third API
cdd_data = data3["cdd"]
cwd_data = data3["cwd"]

# =========================
# Build rows
# =========================

rows = []

for country_code in pr_data.keys():

    dates = pr_data[country_code].keys()

    for date in dates:

        rows.append({
            "country_code": country_code,
            "date": date,

            # Temperature & precipitation
            "precipitation": pr_data[country_code].get(date),
            "temperature_mean": tas_data[country_code].get(date),
            "temperature_max": tasmax_data[country_code].get(date),
            "temperature_min": tasmin_data.get(country_code, {}).get(date),

            # Heat & humidity
            "hot_days_over_40C": hd40_data.get(country_code, {}).get(date),
            "relative_humidity": hurs_data.get(country_code, {}).get(date),

            # Dry/Wet day indicators
            "consecutive_dry_days": cdd_data.get(country_code, {}).get(date),
            "consecutive_wet_days": cwd_data.get(country_code, {}).get(date),
        })

# =========================
# Create DataFrame
# =========================

df = pd.DataFrame(rows)

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# =========================
# Save CSV
# =========================

os.makedirs("../data/raw", exist_ok=True)

output_path = "../data/raw/climate_data.csv"

df.to_csv(output_path, index=False)

print(f"CSV saved successfully to {output_path}")
print(df.head())
print(df.columns)