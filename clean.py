import pandas as pd

df = pd.read_csv("melb_data.csv")

df["BuildingArea"] = df["BuildingArea"].fillna(df["BuildingArea"].median())
df["YearBuilt"] = df["YearBuilt"].fillna(df["YearBuilt"].median())
df["CouncilArea"] = df["CouncilArea"].fillna(df["CouncilArea"].mode()[0])
df["Car"] = df["Car"].fillna(df["Car"].median())

df = df.drop_duplicates()

print("Ab khali kitni bachi:")
print(df.isnull().sum())

df.to_csv("melb_clean.csv", index=False)
print("Ho gaya! Saaf wali file ban gayi")