import numpy as np
import pandas as pd

df = pd.read_csv("housing.csv").drop_duplicates()
extreme = (
    (df["price"] > 2_000_000)
    | (df["area_sqm"] > 1_000)
    | (df["rooms"] > 20)
)
df = df[~extreme].reset_index(drop=True)

def price_flag(row):
    if pd.isna(row["price"]) or pd.isna(row["area_sqm"]):
        return "incomplete"
    if row["price"] / row["area_sqm"] > 3_000:
        return "expensive"
    return "normal"

flag = df.apply(price_flag, axis=1)  # one call per listing
# {'normal': 99, 'expensive': 67, 'incomplete': 34}
print(flag.value_counts().to_dict())

ppsqm = df["price"] / df["area_sqm"]
vector = np.select(
    [ppsqm.isna(), ppsqm > 3_000],
    ["incomplete", "expensive"],
    default="normal",
)
print((flag == vector).all())        # True
numeric = df[["price", "area_sqm", "rooms"]]
# {'price': 245000.0, 'area_sqm': 102.4, 'rooms': 3.0}
print(numeric.apply(lambda col: col.median()).to_dict())
area_band = pd.cut(
    df["area_sqm"],
    bins=[40, 80, 120, 160],
    labels=["small", "medium", "large"],
)
# {'small': 39, 'medium': 92, 'large': 47}
print(area_band.value_counts(sort=False).to_dict())
print(area_band.isna().sum())  # 22
outside = df.loc[area_band.isna() & df["area_sqm"].notna(), "area_sqm"]
# [26.4, 31.1, 164.1, 165.2, 172.0, 182.9, 184.2]
print(sorted(outside.tolist()))

thirds = pd.qcut(df["area_sqm"], q=3, labels=["low", "mid", "high"])
# {'low': 62, 'mid': 61, 'high': 62}
print(thirds.value_counts(sort=False).to_dict())
features = pd.DataFrame({
    "band": pd.cut(
        df["price"],
        bins=[df["price"].min(), 250_000, df["price"].max()],
        labels=["lower", "upper"],
    ),
    "score": df["condition"].map(
        {"poor": 1, "fair": 2, "good": 3, "Excellent": 4}
    ),
    "size": np.select(
        [df["area_sqm"] < 80, df["area_sqm"] < 120],
        ["small", "medium"],
        default="large",
    ),
})
print(features.isna().sum())
wrong = np.select(
    [df["area_sqm"] < 120, df["area_sqm"] < 80],
    ["medium", "small"],
    default="large",
)
# {'medium': 133, 'large': 67}
print(pd.Series(wrong).value_counts().to_dict())
handed = []
numeric.apply(lambda col: handed.append(col.name))
print(handed)                  # ['price', 'area_sqm', 'rooms']
sizes = []
numeric.apply(lambda row: sizes.append(len(row)), axis=1)
print(len(sizes), set(sizes))  # 200 {3}
