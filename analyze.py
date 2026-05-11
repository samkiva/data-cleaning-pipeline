import pandas as pd

df = pd.read_csv("crimes_clean.csv")

print("=" * 50)
print("CRIME ANALYSIS REPORT")
print("=" * 50)

print("\nTop crime types:")
print(df['Crime_Type'].value_counts())

print("\nArrests by crime type:")
print(df.groupby('Crime_Type')['Arrested'].value_counts())

print("\nCrimes by year:")
print(df['Year'].value_counts().sort_index())

print("\nBusiest day of week:")
print(df['DayOfWeek'].value_counts())

print("\nTop districts by crime:")
print(df['District'].value_counts().head(5))

print("\nArrest rate overall:")
arrest_rate = df['Arrested'].value_counts(normalize=True) * 100
print(f"Arrested: {arrest_rate[True]:.1f}%")
print(f"Not arrested: {arrest_rate[False]:.1f}%")
