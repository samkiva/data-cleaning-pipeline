import pandas as pd
import numpy as np

df = pd.read_csv("crimes_messy.csv")

print("=" * 50)
print("STEP 1: INITIAL EXPLORATION")
print("=" * 50)
print(f"Shape: {df.shape}")
print(f"Missing values:\n{df.isnull().sum()}")

# ─── STEP 2: Remove Duplicates ───────────────────────────────
print("\n" + "=" * 50)
print("STEP 2: REMOVE DUPLICATES")
print("=" * 50)

before = len(df)
df = df.drop_duplicates()
after = len(df)
print(f"Removed {before - after} duplicate rows")
print(f"Shape after: {df.shape}")

# ─── STEP 3: Standardise Crime_Type ─────────────────────────
print("\n" + "=" * 50)
print("STEP 3: STANDARDISE CRIME_TYPE")
print("=" * 50)

print(f"Before: {df['Crime_Type'].unique()}")
df['Crime_Type'] = df['Crime_Type'].str.strip().str.title()
df['Crime_Type'] = df['Crime_Type'].fillna("Unknown")
print(f"After: {df['Crime_Type'].unique()}")

# ─── STEP 4: Standardise Location ───────────────────────────
print("\n" + "=" * 50)
print("STEP 4: STANDARDISE LOCATION")
print("=" * 50)

print(f"Before: {df['Location'].unique()}")
df['Location'] = df['Location'].str.strip().str.title()
df['Location'] = df['Location'].replace("", np.nan)
df['Location'] = df['Location'].fillna("Unknown")
print(f"After: {df['Location'].unique()}")

# ─── STEP 5: Fix District ────────────────────────────────────
print("\n" + "=" * 50)
print("STEP 5: FIX DISTRICT")
print("=" * 50)

print(f"Before: {df['District'].unique()}")
df['District'] = df['District'].replace(["N/A", "unknown", "None"], np.nan)
df['District'] = pd.to_numeric(df['District'], errors='coerce')
median_district = df['District'].median()
df['District'] = df['District'].fillna(median_district).astype(int)
print(f"After: {df['District'].unique()}")

# ─── STEP 6: Fix Arrested ────────────────────────────────────
print("\n" + "=" * 50)
print("STEP 6: STANDARDISE ARRESTED")
print("=" * 50)

print(f"Before: {df['Arrested'].unique()}")
true_vals = ["true", "True", "TRUE", "1"]
false_vals = ["false", "False", "FALSE", "0"]
df['Arrested'] = df['Arrested'].apply(
    lambda x: True if x in true_vals else (False if x in false_vals else np.nan)
)
df['Arrested'] = df['Arrested'].fillna(False)
print(f"After: {df['Arrested'].unique()}")

# ─── STEP 7: Fix Date ────────────────────────────────────────
print("\n" + "=" * 50)
print("STEP 7: STANDARDISE DATE")
print("=" * 50)

df['Date'] = pd.to_datetime(df['Date'], format='mixed')
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['DayOfWeek'] = df['Date'].dt.day_name()
print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")
print(f"Sample: {df['Date'].head(3).tolist()}")

# ─── STEP 8: Fix ID ──────────────────────────────────────────
print("\n" + "=" * 50)
print("STEP 8: FIX ID")
print("=" * 50)

df['ID'] = df['ID'].fillna(df['ID'].max() + 1)
df['ID'] = df['ID'].astype(int)
print(f"ID dtype: {df['ID'].dtype}")
print(f"Missing IDs: {df['ID'].isnull().sum()}")

# ─── STEP 9: Handle Missing Coordinates ─────────────────────
print("\n" + "=" * 50)
print("STEP 9: HANDLE MISSING COORDINATES")
print("=" * 50)

missing_coords = df['Latitude'].isnull().sum()
print(f"Missing coordinates: {missing_coords}")
df['Latitude'] = df['Latitude'].fillna(df['Latitude'].median())
df['Longitude'] = df['Longitude'].fillna(df['Longitude'].median())
print(f"Missing after fill: {df['Latitude'].isnull().sum()}")

# ─── STEP 10: Drop Duplicate Flag ────────────────────────────
df = df.drop(columns=['Duplicate_Flag'])

# ─── STEP 11: Final Report ───────────────────────────────────
print("\n" + "=" * 50)
print("STEP 11: FINAL REPORT")
print("=" * 50)
print(f"Final shape: {df.shape}")
print(f"Missing values:\n{df.isnull().sum()}")
print(f"\nColumn types:\n{df.dtypes}")
print(f"\nSample cleaned data:\n{df.head(3)}")

# ─── Save Cleaned Data ───────────────────────────────────────
df.to_csv("crimes_clean.csv", index=False)
print("\nSaved to crimes_clean.csv")
