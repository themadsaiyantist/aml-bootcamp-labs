import pandas as pd

df = pd.read_csv("housing.csv")
before = len(df)
df = df.dropna(subset=["price"])
print(before, len(df))
df["area_was_missing"] = df["area_sqm"].isna()
df["condition_was_missing"] = df["condition"].isna()
fills = {"area_sqm": df["area_sqm"].median(), "condition": "unknown"}
df = df.fillna(fills)
print(df.isna().sum())
print(df["area_was_missing"].sum(), df["condition_was_missing"].sum())
