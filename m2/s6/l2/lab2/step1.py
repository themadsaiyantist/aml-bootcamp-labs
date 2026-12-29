import pandas as pd

df = pd.read_csv("housing.csv").drop_duplicates()
extreme = (
    (df["price"] > 2_000_000)
    | (df["area_sqm"] > 1_000)
    | (df["rooms"] > 20)
)
df = df[~extreme].reset_index(drop=True)

median_area = df.groupby("neighborhood")["area_sqm"].transform("median")
df["area_vs_nb"] = df["area_sqm"] / median_area
# [1.45, 1.0, 1.05]
print(df["area_vs_nb"].head(3).round(2).tolist())
print(df["area_vs_nb"].isna().sum())  # 15
above = (df["area_vs_nb"] > 1).sum()
below = (df["area_vs_nb"] < 1).sum()
on = (df["area_vs_nb"] == 1).sum()
print(above, below, on)               # 90 90 5
two = df.groupby(["neighborhood", "condition"])["area_sqm"].median()
print(two.index.nlevels, len(two))       # 2 26
# 84.8
print(round(two.loc[("Riverside", "poor")], 1))
print(two.unstack().isna().sum().sum())  # 2
rooms_grid = df.pivot_table(
    index="neighborhood",
    columns="rooms",
    values="price",
    aggfunc="size",
    fill_value=0,
)
print(rooms_grid)
print(rooms_grid.to_numpy().sum())
long = rooms_grid.reset_index().melt(
    id_vars="neighborhood",
    var_name="rooms",
    value_name="listings",
)
print(long.shape)
print(long[long["listings"] >= 8])
cond_mean = df.groupby("condition")["price"].transform("mean")
ratio = df["price"] / cond_mean
print(ratio.isna().sum())

grid = df.pivot_table(
    index="neighborhood",
    columns="condition",
    values="price",
    aggfunc="size",
    fill_value=0,
)
print(grid.to_numpy().sum())
