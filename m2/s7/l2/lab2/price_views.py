import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv("housing.csv").drop_duplicates()
num = ["price", "area_sqm", "rooms", "year_built"]
hoods = sorted(df["neighborhood"].unique())

fig, axes = plt.subplots(1, 2, figsize=(16, 6))
print(axes.shape)

left, right = axes
sns.scatterplot(data=df, x="year_built", y="price", hue="neighborhood",
                hue_order=hoods, alpha=0.6, ax=left)
left.set_yscale("log")

print("coolwarm" in plt.colormaps())
ranks = df[num].corr(method="spearman")
sns.heatmap(ranks, annot=True, fmt=".2f", vmin=-1, vmax=1,
            cmap="coolwarm", ax=right)
fig.savefig("price_views.png", dpi=150, bbox_inches="tight")

print(len(left.collections[0].get_offsets()))
print([t.get_text() for t in left.get_legend().get_texts()])
print(left.get_yscale())
print([t.get_text() for t in right.texts])
print(right.collections[0].get_clim())
# three: the scatter, the heatmap and the heatmap's color bar
print(len(fig.axes))
plt.close(fig)
