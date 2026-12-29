import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv("housing.csv").drop_duplicates()

fig, ax = plt.subplots(figsize=(8, 5))
counts, edges, bars = ax.hist(df["area_sqm"], bins=20)
ax.set_xlabel("Area (square meters)")
ax.set_ylabel("Listings")
ax.set_title("Floor area")
fig.savefig("area_hist.png", dpi=150, bbox_inches="tight")
plt.close(fig)

print(int(counts.sum()), len(df))  # 189 204
print(int((counts > 0).sum()))     # 4
bulk = df.loc[df["area_sqm"] < 1000, "area_sqm"]
fig, ax = plt.subplots(figsize=(8, 5))
counts, edges, bars = ax.hist(bulk, bins=20)
fig.savefig("area_hist_bulk.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print(counts.astype(int).tolist())
order = ["poor", "fair", "good", "excellent"]
fig, ax = plt.subplots(figsize=(8, 5))
sns.boxplot(data=df, x="condition", y="area_sqm", order=order, ax=ax)
fig.savefig("area_by_condition.png", dpi=150, bbox_inches="tight")
box = ax.containers[0]
fliers = [len(f.get_ydata()) for f in box.fliers]
fair_points = sorted(box.fliers[1].get_ydata().tolist())
print(fliers)       # [0, 4, 2, 1]
print(fair_points)  # [26.4, 31.1, 165.2, 1850.0]
plt.close(fig)
