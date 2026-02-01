import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import os

# Load data
data_path = "../app/data/incubators_yearly.csv"
df = pd.read_csv(data_path)

# Prepare data
df["Year"] = df["Year"].astype(int)
df["Startups_Incubated"] = pd.to_numeric(df["Startups_Incubated"], errors="coerce")
df.dropna(subset=["Startups_Incubated"], inplace=True)
actual_df = df[df["Type"] == "Actual"].copy()

# Forecast
forecast_rows = []
for incubator in actual_df["Incubator_Name"].unique():
    inc_df = actual_df[actual_df["Incubator_Name"] == incubator]
    if len(inc_df) < 3:
        continue

    X = inc_df["Year"].values.reshape(-1, 1)
    y = inc_df["Startups_Incubated"].values
    model = LinearRegression()
    model.fit(X, y)

    for year in range(2025, 2031):
        pred = model.predict([[year]])[0]
        noise = np.random.normal(0, 3)
        forecast = max(0, round(pred + noise))
        forecast_rows.append({
            "Incubator_Name": incubator,
            "Location": inc_df["Location"].iloc[0],
            "Year": year,
            "Startups_Incubated": forecast,
            "Type": "Forecast"
        })

forecast_df = pd.DataFrame(forecast_rows)
final_df = pd.concat([actual_df, forecast_df], ignore_index=True)
final_df = final_df.sort_values(by=["Incubator_Name", "Year"])

# ➕ Add Trend_Classification
trend_labels = []
for incubator, group in final_df.groupby("Incubator_Name"):
    group = group.sort_values("Year")
    yoy_growth = group["Startups_Incubated"].pct_change() * 100
    avg_growth = yoy_growth.mean()

    if avg_growth > 5:
        trend = "Growth"
    elif avg_growth < -5:
        trend = "Decline"
    else:
        trend = "Stable"

    trend_labels.extend([trend] * len(group))

final_df["Trend_Classification"] = trend_labels

# Save file
output_path = "../app/data/incubators_forecasted.csv"
os.makedirs(os.path.dirname(output_path), exist_ok=True)
final_df.to_csv(output_path, index=False)

print("✅ Forecast with Trend_Classification saved.")
