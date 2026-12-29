import numpy as np
import pandas as pd
import torch
from torch import nn

listings = pd.read_csv("listings.csv")
rooms = torch.tensor(listings["rooms"].to_numpy(), dtype=torch.float32)
price = torch.tensor(listings["price"].to_numpy(), dtype=torch.float32)
z = (rooms - rooms.mean()) / rooms.std(correction=0)
X, y = z.unsqueeze(1), price.unsqueeze(1)

torch.manual_seed(42)
model = nn.Linear(1, 1)
loss_fn = nn.MSELoss()
print(model)
print(f"{model.weight.item():.4f} {model.bias.item():.4f}")
out = model(X)
loss = loss_fn(out, y)
print(out.shape, f"{loss.item():.4e}")
print(torch.equal(loss, ((y - out) ** 2).mean()))
try:
    model(z)
except RuntimeError as err:
    print(err)
try:
    model(X.double())
except RuntimeError as err:
    print(err)
lr = 0.1
for epoch in range(1, 101):
    out = model(X)
    loss = loss_fn(out, y)
    loss.backward()
    with torch.no_grad():
        for p in model.parameters():
            p -= lr * p.grad
    for p in model.parameters():
        p.grad = None
    if epoch in (1, 20, 40, 100):
        print(epoch, f"{loss.item():.4e}")
print(f"{model.weight.item():,.2f} {model.bias.item():,.2f}")

A = np.column_stack([z.numpy().astype(np.float64), np.ones(len(z))])
w_ls, b_ls = np.linalg.lstsq(A, price.numpy().astype(np.float64), rcond=None)[0]
print(f"{w_ls:,.2f} {b_ls:,.2f}")
fitted = [model.weight.item(), model.bias.item()]
print(np.allclose(fitted, [w_ls, b_ls], rtol=1e-4))
print(round(fitted[0] / rooms.std(correction=0).item(), 2))
with torch.no_grad():
    out = model(X)
    print(f"{loss_fn(out, y).item():.4e} {loss_fn(out, price).item():.4e}")
