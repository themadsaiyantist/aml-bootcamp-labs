import pandas as pd

df = pd.read_csv("housing.csv")
print(df.dtypes)
for col in ["rooms", "price"]:
    try:
        print(col, df[col].astype(int).dtype)
    except ValueError as err:
        print(col, type(err).__name__)
df["price"] = df["price"].astype("Int64")
print(df["price"].dtype, df["price"].isna().sum())
years = df["year_built"].astype(str)
print(years.head(3).tolist(), years.dtype)
