import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

listings = pd.read_csv("listings.csv")
houses = listings[listings["property_type"] == "house"]
houses = houses.dropna(subset=["area_sqm"])
area = houses["area_sqm"].to_numpy()
price = houses["price"].to_numpy()
print(len(price))              # 770

grid = np.arange(0, 6_001, 1.0)
losses = np.array([np.mean((price - w * area) ** 2) for w in grid])
best = grid[np.argmin(losses)]
w_ls, ssr, rank, sv = np.linalg.lstsq(area[:, np.newaxis], price)
print(best)                    # 3515.0
print(f"{losses.min():,.0f}")  # 27,999,084,702
print(np.round(w_ls, 2))       # [3514.56]
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(grid, losses)
ax.axvline(best, linestyle="--", color="black", label=f"lowest loss at w = {best:.0f}")
ax.set_xlabel("w, price per square meter")
ax.set_ylabel("mean squared error")
ax.legend()
fig.savefig("house_loss.png", dpi=150, bbox_inches="tight")

drawn_w, drawn_loss = ax.lines[0].get_xdata(), ax.lines[0].get_ydata()
print(len(ax.lines), len(drawn_w))     # 2 6001
print(drawn_w[np.argmin(drawn_loss)])  # 3515.0
plt.close(fig)
candidates = np.arange(0, 1_500_001, 1_000)
sq_losses = np.array([np.mean((price - c) ** 2) for c in candidates])
best_c = candidates[np.argmin(sq_losses)]
ones = np.ones((len(price), 1))
w_c, ssr, rank, sv = np.linalg.lstsq(ones, price)
print(best_c)                     # 528000
print(round(price.mean(), 2))     # 527529.87
print(np.round(w_c, 2))           # [527529.87]
distance = (best_c - price.mean()) ** 2
# True: the houses' variance plus the squared distance
print(np.isclose(sq_losses.min(), np.var(price) + distance))

misses = np.sort((price - price.mean()) ** 2)[::-1]
top = len(price) // 100           # 7 houses, 1 in 100
share = misses[:top].sum() / misses.sum()
print(round(share, 3))            # 0.126
print(f"{sq_losses.min():,.0f}")  # 46,584,851,948
# the line's 27,999,084,702 on the same 770 houses is far lower
