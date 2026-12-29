import numpy as np
import pandas as pd
import torch

listings = pd.read_csv("listings.csv")
rooms = torch.tensor(listings["rooms"].to_numpy(), dtype=torch.float32)
price = torch.tensor(listings["price"].to_numpy(), dtype=torch.float32)
print(rooms.shape, rooms.dtype)  # torch.Size([3000]) torch.float32

w = torch.tensor(0.0, requires_grad=True)
b = torch.tensor(0.0, requires_grad=True)
for epoch in range(1, 11):
    loss = ((price - (w * rooms + b)) ** 2).mean()
    loss.backward()
    with torch.no_grad():
        w -= 0.1 * w.grad
        b -= 0.1 * b.grad
    w.grad, b.grad = None, None
    print(epoch, f"{loss.item():.4e}", f"{w.item():,.0f}")
print(f"{1 / (2 * (rooms ** 2).mean().item()):.4f}")
# The loss grows about five times an epoch and w changes sign every
# epoch: 0.1 is three times the one-step rate for the raw room count,
# past twice it, so every step lands farther out than it started.
mean = rooms.mean()
sd = rooms.std(correction=0)
zr = (rooms - mean) / sd
# 3.57 1.7084
print(round(mean.item(), 2), round(sd.item(), 4))

w = torch.tensor(0.0, requires_grad=True)
b = torch.tensor(0.0, requires_grad=True)
for epoch in range(1, 101):
    loss = ((price - (w * zr + b)) ** 2).mean()
    loss.backward()
    with torch.no_grad():
        w -= 0.1 * w.grad
        b -= 0.1 * b.grad
    w.grad, b.grad = None, None
    if epoch % 10 == 0:
        print(epoch, f"{loss.item():.4e}", round(w.item()), round(b.item()))
price_np = listings["price"].to_numpy()
Z = np.column_stack([np.ones(len(zr)), zr.numpy().astype(np.float64)])
coef, ssr, rank, sv = np.linalg.lstsq(Z, price_np)
print(np.round(coef, 2))              # [380763.   132899.24]
# True
print(np.allclose([b.item(), w.item()], coef, rtol=1e-4))
# 2.0467e+10, the loop's last loss
print(f"{np.mean((price_np - Z @ coef) ** 2):.4e}")
with torch.no_grad():
    print(f"{(w / sd).item():,.2f}")  # 77,791.18
# 380763 380763
print(round(b.item()), round(price.mean().item()))
