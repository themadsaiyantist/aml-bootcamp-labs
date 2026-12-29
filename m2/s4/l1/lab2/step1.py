import pandas as pd

sample = pd.DataFrame({
    "price": [310000, 245000, 189000, 402000, 268000],
    "area_sqm": [82.5, 64.0, 120.3, 95.1, 77.0],
    "rooms": [3, 2, 4, 3, 2],
    "condition": ["good", "fair", "good", "excellent", "poor"],
})
print(sample.shape)
print(list(sample.columns))
print(sample.dtypes)
print(type(sample["rooms"]), sample["rooms"].shape)
print(type(sample[["rooms"]]), sample[["rooms"]].shape)
housing = pd.read_csv("housing.csv")
print(housing.shape)                    # (209, 7)

print(housing.head())
print(housing.tail())
# Row 3 has no price, and the last five rows repeat the first five.

housing.info()
# Gaps: price 20 (189 of 209), area_sqm 15, condition 1, listing_date 3.

print(housing.describe())
# Largest area 2400.0 square meters, largest room count 99. Neither fits
# the rest of its column, whose 75% rows are 124.55 and 5.

print(housing["condition"].value_counts(dropna=False))
# 24 listings in poor condition, and 1 with no condition at all.

print(housing["year_built"].nunique())  # 71
