import pandas as pd

df = pd.read_csv("housing.csv").drop_duplicates()
num = ["price", "area_sqm", "rooms", "year_built"]


def report(frame, label):
    pearson = frame["year_built"].corr(frame["price"])
    ranks = frame[["year_built", "price"]].corr(method="spearman")
    spearman = ranks.loc["year_built", "price"]
    print(f"{label}: pearson {pearson:.3f}, spearman {spearman:.3f}")


report(df, "all")
print(df.loc[df["year_built"] < 1950, ["price", "year_built"]])
report(df[df["year_built"] >= 1950], "from 1950")
pair_rows = len(df[["year_built", "price"]].dropna())
complete = df[num].dropna()
listwise = complete["year_built"].corr(complete["price"])

print(pair_rows, len(complete))  # 185 170
print(f"{listwise:.3f}")         # -0.190

pearson_m = df.corr(numeric_only=True)
spearman_m = df.corr(method="spearman", numeric_only=True)
print((pearson_m - spearman_m).round(3))
# price and area_sqm disagree most, 0.742 apart, the one listing
# from Theory. The year_built coefficient lets you claim that in
# these 185 listings, year built and price show no consistent
# relationship once the 1911 listing is set aside. It does not let
# you claim that age has no effect on price, or any effect at all.
