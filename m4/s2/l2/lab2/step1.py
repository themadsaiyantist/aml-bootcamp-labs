import numpy as np
import pandas as pd
import torch
from torch import nn

listings = pd.read_csv("listings.csv")
has_area = listings.dropna(subset=["area_sqm"])
dist = torch.tensor(has_area["distance_km"].to_numpy(), dtype=torch.float32)
price = torch.tensor(has_area["price"].to_numpy(), dtype=torch.float32)
z = (dist - dist.mean()) / dist.std(correction=0)
X, y = z.unsqueeze(1), price.unsqueeze(1)


class Neuron(nn.Module):
    def __init__(self):
        super().__init__()
        self.linear = nn.Linear(1, 1)

    def forward(self, x):
        return self.linear(x)


torch.manual_seed(42)
model = Neuron()
loss_fn = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
print([name for name, p in model.named_parameters()])
optimizer.step()
print(f"{model.linear.weight.item():.4f}")

before = model.linear.weight.detach().clone()
loss = loss_fn(model(X), y)
loss.backward()
grad = model.linear.weight.grad.clone()
optimizer.step()
print(torch.equal(model.linear.weight, before.add(grad, alpha=-0.1)))
print(torch.allclose(model.linear.weight, before - 0.1 * grad))
print(f"{model.linear.weight.grad.item():.4e}")
optimizer.zero_grad()
print(model.linear.weight.grad)
torch.manual_seed(42)
model = Neuron()
optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
for epoch in range(1, 101):
    out = model(X)
    loss = loss_fn(out, y)
    loss.backward()
    optimizer.step()
    optimizer.zero_grad()
    if epoch in (1, 20, 40, 100):
        print(epoch, f"{loss.item():.4e}")
print(f"{model.linear.weight.item():,.2f} {model.linear.bias.item():,.2f}")

A = np.column_stack([z.numpy().astype(np.float64), np.ones(len(z))])
w_ls, b_ls = np.linalg.lstsq(A, price.numpy().astype(np.float64), rcond=None)[0]
print(f"{w_ls:,.2f} {b_ls:,.2f}")
fitted = [model.linear.weight.item(), model.linear.bias.item()]
print(np.allclose(fitted, [w_ls, b_ls], rtol=1e-4))
print(round(fitted[0] / dist.std(correction=0).item(), 2))
