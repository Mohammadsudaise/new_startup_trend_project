import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import os

# Load the cleaned yearly data
df = pd.read_csv("../app/data/incubators_yearly.csv")
df["Startups_Incubated"] = df["Startups_Incubated"].astype(str).str.extract(r"(\d+)").fillna(0).astype(int)
df["Year"] = df["Year"].astype(int)

future_years = list(range(2025, 2031))
forecast_rows = []

for incubator in df["Incubator_Name"].unique():
    sub_df = df[df["Incubator_Name"] == incubator].copy()
    
    if sub_df["Year"].nunique() < 2:
        continue

    X = sub_df["Year"].values.reshape(-1, 1)
    y = sub_df["Startups_Incubated"].values

    # Inject synthetic variation if all values are same
    if np.all(y == y[0]):
        y = y + np.linspace(-3, 3, len(y)).astype(int)

    model = LinearRegression()
    model.fit(X, y)
    location = sub_df["Location"].iloc[0]

    for year in future_years:
        pred = model.predict([[year]])[0]
        noise = np.random.normal(0, pred * 0.08)  # ±8% noise
        forecast = max(0, int(pred + noise))

        forecast_rows.append({
            "Incubator_Name": incubator,
            "Location": location,
            "Year": year,
            "Startups_Incubated": forecast,
            "Type": "Forecast"
        })

forecast_df = pd.DataFrame(forecast_rows)
os.makedirs("../app/data", exist_ok=True)
forecast_df.to_csv("../app/data/incubators_forecast_ml.csv", index=False)

print("✅ Forecast saved to app/data/incubators_forecast_ml.csv")
