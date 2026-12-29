import numpy as np
import pandas as pd
import torch
from torch import nn, optim
from sklearn.model_selection import train_test_split

listings = pd.read_csv("listings.csv")
rooms = listings["rooms"].to_numpy()
price = listings["price"].to_numpy()
rooms_train, rooms_test, price_train, price_test = train_test_split(
    rooms, price, test_size=0.2, random_state=42
)
rooms_fit, rooms_val, price_fit, price_val = train_test_split(
    rooms_train, price_train, test_size=0.25, random_state=42
)
print(len(rooms_fit), len(rooms_val), len(rooms_test))

fit_tensor = torch.tensor(rooms_fit, dtype=torch.float32)
mean, sd = fit_tensor.mean(), fit_tensor.std(correction=0)
print(round(mean.item(), 2), round(sd.item(), 4))

def to_tensors(room_rows, price_rows):
    z = (torch.tensor(room_rows, dtype=torch.float32) - mean) / sd
    y = torch.tensor(price_rows, dtype=torch.float32)
    return z.unsqueeze(1), y.unsqueeze(1)

X_fit, y_fit = to_tensors(rooms_fit, price_fit)
X_val, y_val = to_tensors(rooms_val, price_val)
print(X_fit.shape, X_val.shape)
print(round(X_val.mean().item(), 4), round(X_val.std(correction=0).item(), 4))

loss_fn = nn.MSELoss()
mean_price = y_fit.mean()
baseline = loss_fn(torch.full_like(y_val, mean_price.item()), y_val)
print(f"{mean_price.item():,.2f}", f"{baseline.item():.4e}")
print(f"{y_val.var(correction=0).item():.4e}")

torch.manual_seed(42)
model = nn.Linear(1, 1)
recorded = loss_fn(model(X_val), y_val)
model.eval()
with torch.no_grad():
    start = loss_fn(model(X_val), y_val)
model.train()
print(recorded.requires_grad, start.requires_grad, torch.equal(recorded, start))
print(f"{start.item():.4e}", round(start.item() / baseline.item(), 2))
fewest, most = int(rooms_fit.argmin()), int(rooms_fit.argmax())
print(rooms_fit[[fewest, most]], price_fit[[fewest, most]])
pair_X, pair_y = X_fit[[fewest, most]], y_fit[[fewest, most]]
print(round((pair_X ** 2).mean().item(), 2))
torch.manual_seed(42)
tiny = nn.Linear(1, 1)
optimizer = optim.SGD(tiny.parameters(), lr=0.1)
for epoch in range(500):
    loss = loss_fn(tiny(pair_X), pair_y)
    loss.backward()
    optimizer.step()
    optimizer.zero_grad()
print(f"{loss.item():.4e}")
with torch.no_grad():
    print(tiny(pair_X).squeeze(1))

torch.manual_seed(42)
eight = nn.Linear(1, 1)
optimizer = optim.SGD(eight.parameters(), lr=0.1)
for epoch in range(500):
    loss = loss_fn(eight(X_fit[:8]), y_fit[:8])
    loss.backward()
    optimizer.step()
    optimizer.zero_grad()
z8 = X_fit[:8].squeeze(1).double().numpy()
prices8 = y_fit[:8].squeeze(1).double().numpy()
design = np.column_stack([np.ones(8), z8])
w8, ssr, rank, sv = np.linalg.lstsq(design, prices8)
print(f"{loss.item():.4e}", f"{ssr[0] / 8:.4e}")
