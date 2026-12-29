import pandas as pd

df = pd.read_csv("housing.csv")
before = df.memory_usage(deep=True).sum()
for col in ["rooms", "year_built"]:
    df[col] = pd.to_numeric(df[col], downcast="integer")
after = df.memory_usage(deep=True).sum()
print(before, after, before - after)
print(df["rooms"].dtype, df["year_built"].dtype)
