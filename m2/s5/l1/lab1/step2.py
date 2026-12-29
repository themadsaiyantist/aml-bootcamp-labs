import pandas as pd

df = pd.read_csv("housing.csv")
report = pd.DataFrame({
    "missing": df.isna().sum(),
    "share": df.isna().mean().round(3),
})
print(report)
print(df.isna().any(axis=1).sum())
print(df.notna().all(axis=1).sum())
