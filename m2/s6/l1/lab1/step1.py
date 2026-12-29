import numpy as np
import pandas as pd

df = pd.read_csv("housing.csv").drop_duplicates()
extreme = (
    (df["price"] > 2_000_000)
    | (df["area_sqm"] > 1_000)
    | (df["rooms"] > 20)
)
df = df[~extreme].reset_index(drop=True)

# rooms is never missing, so only the 19 unpriced rows are NaN
df["price_per_room"] = df["price"] / df["rooms"]
print(df["price_per_room"].isna().sum())  # 19
# [218500.0, 53600.0, 44666.7]
print(df["price_per_room"].head(3).round(1).tolist())

# narrowest condition first, the first match wins
conditions = [df["rooms"] <= 2, df["rooms"] <= 4]
df["rooms_band"] = np.select(conditions, ["compact", "standard"], default="large")
# {'large': 70, 'compact': 69, 'standard': 61}
print(df["rooms_band"].value_counts().to_dict())
zone = {
    "Downtown": "central",
    "Riverside": "central",
    "Hillcrest": "north",
    "Northend": "north",
    "Eastgate": "east",
    "Lakeview": "west",
}
df["zone"] = df["neighborhood"].map(zone)
print(df["zone"].isna().sum())  # 36
# ['Southgate'], unique() lists each distinct value once
print(df.loc[df["zone"].isna(), "neighborhood"].unique().tolist())
def listing_year(d):
    if pd.isna(d):     # three listings have no date
        return None
    return int(d[:4])  # '2024-10-27' gives 2024

df["listing_year"] = df["listing_date"].apply(listing_year)
print(df["listing_year"].dtype)
df["listing_year"] = df["listing_year"].astype("Int64")
print(df["listing_year"].value_counts(dropna=False))
