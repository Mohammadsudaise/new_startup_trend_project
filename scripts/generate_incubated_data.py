import pandas as pd
import os
import numpy as np

# Load the startup trend data
df = pd.read_csv("app/data/generated_startup_trend_data.csv")

# Define function to simulate incubator-wise actuals (2015–2024)
def generate_yearly_actuals(df):
    incubators = df["incubation_centre"].unique()
    years = list(range(2015, 2025))
    all_data = []

    for inc in incubators:
        base = np.random.randint(3, 20)
        for year in years:
            growth = np.random.normal(1.1, 0.2)
            fluctuation = np.random.randint(-3, 3)
            startups = max(0, int(base * (growth ** (year - 2015)) + fluctuation))
            all_data.append({
                "Incubator_Name": inc,
                "Location": df[df["incubation_centre"] == inc]["location"].iloc[0] if "location" in df.columns else "J&K",
                "Year": year,
                "Startups_Incubated": startups,
                "Type": "Actual"
            })

    return pd.DataFrame(all_data)

# Generate the yearly actuals
yearly_df = generate_yearly_actuals(df)

# Save the output
output_path = "app/data/incubators_yearly.csv"
os.makedirs(os.path.dirname(output_path), exist_ok=True)
yearly_df.to_csv(output_path, index=False)

print("✅ Year-wise data saved to app/data/incubators_yearly.csv")
