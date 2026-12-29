import numpy as np
import pandas as pd
import torch

listings = pd.read_csv("listings.csv")
rooms = torch.tensor(listings["rooms"].to_numpy(), dtype=torch.float64)
price = torch.tensor(listings["price"].to_numpy(), dtype=torch.float64)
w = torch.tensor(80000.0, dtype=torch.float64, requires_grad=True)
b = torch.tensor(100000.0, dtype=torch.float64, requires_grad=True)

scaled = w * rooms
pred = scaled + b
residual = price - pred
squared = residual ** 2
loss = squared.mean()
for t in [scaled, pred, residual, squared, loss]:
    print(t.grad_fn.name(), t.is_leaf)
print(f"{loss.item():,.0f}")

grads = torch.autograd.grad(loss, [w, b])
print(grads)
print(w.grad, b.grad)
loss = ((price - (w * rooms + b)) ** 2).mean()
loss.backward()
print(f"{w.grad.item():,.3f}")  # 46,462.000
print(f"{b.grad.item():,.3f}")  # 9,407.333

rooms_np, price_np = rooms.numpy(), price.numpy()
pred_np = 80000.0 * rooms_np + 100000.0
hand_w = np.mean(-2 * rooms_np * (price_np - pred_np))
hand_b = np.mean(-2 * (price_np - pred_np))
# True True
print(torch.allclose(w.grad, torch.tensor(hand_w)), torch.allclose(b.grad, torch.tensor(hand_b)))

try:
    loss.backward()
except RuntimeError as err:
    print(err)
try:
    pred.backward()
except RuntimeError as err:
    print(err)
