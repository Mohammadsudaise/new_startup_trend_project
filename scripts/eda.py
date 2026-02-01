import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load cleaned data
df = pd.read_csv('../data/incubators_clean.csv')

# Convert to numeric and drop missing
df['Startups_Incubated'] = pd.to_numeric(df['Startups_Incubated'], errors='coerce')
df = df.dropna(subset=['Startups_Incubated'])

# Sort and take top 10
top_df = df.sort_values(by='Startups_Incubated', ascending=False).head(10)

# Plotting
plt.figure(figsize=(12, 6))
sns.barplot(data=top_df, x='Startups_Incubated', y='Incubator_Name', palette='viridis')
plt.title("Top 10 Incubators by Number of Startups Incubated")
plt.xlabel("Startups Incubated")
plt.ylabel("Incubator Name")
plt.tight_layout()
plt.show()
