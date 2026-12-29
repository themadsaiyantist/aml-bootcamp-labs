import numpy as np
import pandas as pd

listings = pd.read_csv("listings.csv")
houses = listings[listings["property_type"] == "house"]
houses = houses.dropna(subset=["area_sqm"])
area = houses["area_sqm"].to_numpy()
price = houses["price"].to_numpy()
print(len(price))             # 770


def mse(w):
    return np.mean((price - w * area) ** 2)


w_ls, ssr, rank, sv = np.linalg.lstsq(area[:, np.newaxis], price)
bottom = w_ls[0]
print(round(bottom, 2))       # 3514.56
print(f"{mse(3_000):,.0f}")   # 34,362,707,753
print(f"{mse(bottom):,.0f}")  # 27,999,080,100
for w in [3_000.0, bottom, 4_000.0]:
    up = mse(w + 1) - mse(w)
    down = mse(w - 1) - mse(w)
    print(round(w, 2), f"{up:,.0f}", f"{down:,.0f}")
# at 3000 one unit up lowers the loss and one unit down raises it,
# so the slope is negative, at 4000 the reverse, so it is positive,
# and at the bottom both sides rise by the same 24,034, so it is zero
def centered(f, w, h=1e-3):
    return (f(w + h) - f(w - h)) / (2 * h)


for h in [1.0, 1e-3, 1e-8]:
    print(h, f"{centered(mse, 3_000, h):,.3f}")
forward = (mse(3_000 + 1e-3) - mse(3_000)) / 1e-3
print(f"{forward:,.3f}")                    # -24,734,109.238
print(round(np.mean(area ** 2) * 1e-3, 3))  # 24.034
# 1.0 and 1e-3 agree to the hundredth. 1e-8 drifts by 781, because
# the two losses of 34 billion agree in ten digits and dividing
# their difference by 2e-8 magnifies the rounding they carry. The
# forward difference is off by 24.03, the bend of the curve across
# one step of 1e-3, which is mean(area ** 2) times h.
def raw(w):
    return np.mean(price - w * area)   # 3.1.3's raw residual score


print(round(-np.mean(area), 3))        # -150.108
print(round(centered(raw, 3_000), 3))  # -150.108
print(round(centered(raw, 6_000), 3))  # -150.108
print(f"{raw(3_000):,.0f}")            # 77,207
print(f"{raw(6_000):,.0f}")            # -373,116
# the slope is -150.108, the mean area with a minus sign, at every
# w: the score falls at the same rate forever and never flattens,
# so it has no bottom and a scan returns the last candidate it tried
