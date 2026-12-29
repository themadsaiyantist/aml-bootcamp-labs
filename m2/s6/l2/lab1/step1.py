import pandas as pd

df = pd.read_csv("housing.csv").drop_duplicates()
extreme = (
    (df["price"] > 2_000_000)
    | (df["area_sqm"] > 1_000)
    | (df["rooms"] > 20)
)
df = df[~extreme].reset_index(drop=True)

by_condition = df.groupby("condition")
side = pd.DataFrame({
    "size": by_condition.size(),
    "count": by_condition["price"].count(),
})
print(side)
print(side.sum().to_dict(), len(df))
# size misses 1 row, the listing with no condition.
# count also misses the 19 listings with no price.
print(df.groupby("condition", dropna=False).size().to_dict())

report = df.groupby("condition", dropna=False).agg(
    listings=("price", "size"),
    priced=("price", "count"),
    mean_price=("price", "mean"),
    median_price=("price", "median"),
).round(0)
print(report)
print(report["listings"].sum() == len(df))
