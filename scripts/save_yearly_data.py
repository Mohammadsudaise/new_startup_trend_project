import pandas as pd
import os

# Load raw incubators data
df = pd.read_csv("../app/data/incubators_clean.csv")

# Clean "Startups_Incubated" column: convert "72+" → 72
df["Startups_Incubated"] = (
    df["Startups_Incubated"]
    .astype(str)
    .str.extract(r"(\d+)")
    .fillna(0)
    .astype(int)
)

# Expand data year-wise from 2015 to 2024
records = []
for _, row in df.iterrows():
    for year in range(2015, 2025):
        records.append({
            "Incubator_Name": row["Incubator_Name"],
            "Location": row["Location"],
            "Year": year,
            "Startups_Incubated": row["Startups_Incubated"],
        })

# Save to app/data/
output_path = "../app/data/incubators_yearly.csv"
os.makedirs(os.path.dirname(output_path), exist_ok=True)
pd.DataFrame(records).to_csv(output_path, index=False)

print("✅ Year-wise data saved to", output_path)
