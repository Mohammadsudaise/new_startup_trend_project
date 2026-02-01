# ✅ Step 1: Import pandas
import pandas as pd

# ✅ Step 2: Set file path and sheet name
file_path = '../data/J&K.xlsx'
sheet_name = 'Table 1'

# ✅ Step 3: Load Excel file
df_raw = pd.read_excel(file_path, sheet_name=sheet_name)

# ✅ Step 4: Skip the first row (title), reset index
df = df_raw[1:].reset_index(drop=True)

# ✅ Step 5: Rename columns
df.columns = [
    'Sr_No',
    'Incubator_Name',
    'Empty_1',
    'Location',
    'Empty_2',
    'Startups_Incubated',
    'IPs_Patents',
    'CEO_Contact',
    'Empty_3',
    'Empty_4',
    'Focus_Area'
]

# ✅ Step 6: Drop empty/unwanted columns
df = df.drop(columns=['Empty_1', 'Empty_2', 'Empty_3', 'Empty_4'])

# ✅ Step 7: Drop rows where incubator name is missing
df = df[df['Incubator_Name'].notna()].reset_index(drop=True)

# ✅ Step 8: Save to CSV
df.to_csv('../data/incubators_clean.csv', index=False)

# ✅ Step 9: Print message
print("✅ Cleaned data saved as 'data/incubators_clean.csv'")
