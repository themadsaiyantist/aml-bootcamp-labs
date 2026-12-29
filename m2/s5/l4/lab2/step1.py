import pandas as pd

df = pd.read_csv("housing.csv").drop_duplicates()

# (a) fences and z-scores on the area
area = df["area_sqm"]
a1 = area.quantile(0.25)
a3 = area.quantile(0.75)
a_low = a1 - 1.5 * (a3 - a1)
a_high = a3 + 1.5 * (a3 - a1)
print(round(a_low, 2), round(a_high, 2))  # 24.15 185.35
area_out = (area < a_low) | (area > a_high)
print(area_out.sum())                     # 2
z_area = (area - area.mean()) / area.std()
print((z_area.abs() > 3).sum())           # 2

# (b) flag the prices, cap the areas, count before the cap
price = df["price"]
p1 = price.quantile(0.25)
p3 = price.quantile(0.75)
p_low = p1 - 1.5 * (p3 - p1)
p_high = p3 + 1.5 * (p3 - p1)
df["price_outlier"] = (price < p_low) | (price > p_high)
print(df["price_outlier"].sum())          # 2
changes = area_out.sum()
print(changes)                            # 2
df["area_sqm"] = area.clip(a_low, a_high)

# (c) rename, sort, renumber, in that order
df = df.rename(columns={"area_sqm": "area_m2"})
df = df.sort_values(
    ["neighborhood", "price"], ascending=[True, False], na_position="last"
)
df = df.reset_index(drop=True)
cols = ["neighborhood", "price", "area_m2", "price_outlier"]
print(df[cols].head(5))
print(df.index[:3].tolist(), df.index[-1])
