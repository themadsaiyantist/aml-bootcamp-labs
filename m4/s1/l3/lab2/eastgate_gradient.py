import numpy as np
import pandas as pd

listings = pd.read_csv("listings.csv")
eastgate = listings[listings["neighborhood"] == "Eastgate"]
eastgate = eastgate.dropna(subset=["area_sqm"])
area = eastgate["area_sqm"].to_numpy()
price = eastgate["price"].to_numpy()
print(len(price))                    # 331


def mse(w):
    return np.mean((price - w * area) ** 2)


def centered(f, w, h=1e-3):
    return (f(w + h) - f(w - h)) / (2 * h)


w = 4_000.0
a0, p0 = area[0], price[0]           # 30.5 and 169000
r = p0 - w * a0                      # 47000.0, the line underprices it
dL_dw = 2 * r * (-1.0) * a0          # square, subtract, multiply
print(dL_dw)                         # -2867000.0


def first(w):
    return (p0 - w * a0) ** 2


print(round(centered(first, w), 3))  # -2867000.001
def dmse_dw(w):
    return np.mean(-2 * area * (price - w * area))


print(f"{dmse_dw(w):,.3f}")                 # -34,472,449.426
print(f"{centered(mse, w):,.3f}")           # -34,472,449.432
w_zero = np.sum(area * price) / np.sum(area ** 2)
w_ls, ssr, rank, sv = np.linalg.lstsq(area[:, np.newaxis], price)
print(round(w_zero, 2), np.round(w_ls, 2))  # 5372.75 [5372.75]
def mse2(w, b):
    return np.mean((price - (w * area + b)) ** 2)


def gradient(w, b):
    residual = price - (w * area + b)
    dL_dw = np.mean(-2 * area * residual)
    dL_db = np.mean(-2 * residual)
    return np.array([dL_dw, dL_db])


for g in gradient(4_000, 50_000):
    print(f"{g:,.3f}")
print(f"{centered(lambda w: mse2(w, 50_000), 4_000):,.3f}")
print(f"{centered(lambda b: mse2(4_000, b), 50_000):,.3f}")
ones = np.ones(len(area))
coef, ssr, rank, sv = np.linalg.lstsq(np.column_stack([ones, area]), price)
b_fit, w_fit = coef
print(round(b_fit), round(w_fit, 1))  # 78278 4728.0
print(gradient(w_fit, b_fit))         # [-5.22215921e-08 -5.14900396e-10]
# True: zero to a millionth, on a loss of 21 billion
print(np.allclose(gradient(w_fit, b_fit), 0, atol=1e-6))
dL_dw = dmse_dw(w)
print(f"{mse(w):,.0f}")                 # 45,117,999,033
for lr in [1e-5, 1e-4]:
    w_new = w - lr * dL_dw
    print(lr, round(w_new, 2), f"{mse(w_new):,.0f}")
rate = 1 / (2 * np.mean(area ** 2))
print(f"{rate:.4e}")                    # 3.9822e-05
print(round(w - rate * dL_dw, 2))       # 5372.75
print(f"{mse(w - rate * dL_dw):,.0f}")  # 21,456,888,643
# 1e-4 overshot: it is 2.5 times the one-step rate, so the step
# covers 2.5 times the distance to the bottom and lands 1.5 of that
# distance past it, farther out than 4,000 was, where the loss is
# higher. On this loss any rate above twice the one-step rate does.
