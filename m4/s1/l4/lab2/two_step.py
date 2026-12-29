import numpy as np
import pandas as pd
import torch

listings = pd.read_csv("listings.csv")
has_area = listings.dropna(subset=["area_sqm"])
area = torch.tensor(has_area["area_sqm"].to_numpy())
price = torch.tensor(has_area["price"].to_numpy(), dtype=torch.float64)
w = torch.tensor(3000.0, dtype=torch.float64, requires_grad=True)
b = torch.tensor(50000.0, dtype=torch.float64, requires_grad=True)

def mse_wb(w, b):
    return ((price - (w * area + b)) ** 2).mean()

before = mse_wb(w, b)
print(f"{before.item():,.0f}")  # 18,493,503,179
before.backward()
# -7,707,309.092 -66,531.617
print(f"{w.grad.item():,.3f} {b.grad.item():,.3f}")
mse_wb(w, b).backward()
# -15,414,618.184 -133,063.235, each the sum of two walks
print(f"{w.grad.item():,.3f} {b.grad.item():,.3f}")
# tensor(0., dtype=torch.float64) tensor(0., dtype=torch.float64)
print(w.grad.zero_(), b.grad.zero_())
mse_wb(w, b).backward()
# -7,707,309.092 -66,531.617
print(f"{w.grad.item():,.3f} {b.grad.item():,.3f}")
with torch.no_grad():
    w -= 1e-5 * w.grad
    b -= 1e-5 * b.grad
print(f"{w.item():,.3f} {b.item():,.3f}")  # 3,077.073 50,000.665
print(w.is_leaf, b.is_leaf)                # True True

with torch.no_grad():
    after = mse_wb(w, b)
print(f"{after.item():,.0f}")              # 17,969,218,178
print(np.round((w * area + b).detach().numpy()[:3]))
print(torch.autograd.gradcheck(mse_wb, (w, b)))
print(f"{w.grad.item():,.3f} {b.grad.item():,.3f}")
