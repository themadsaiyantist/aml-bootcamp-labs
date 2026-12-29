import math
import torch
from torch import optim
from torch.utils.data import TensorDataset, DataLoader
from prep_net import X_fit, y_fit, X_val, y_val, val_rows
from train_loop import loss_fn, network, run, validate, score

print(math.ceil(len(X_fit) / 32), len(X_fit) % 32)
dataset = TensorDataset(X_fit, y_fit)
loader = DataLoader(dataset, batch_size=32, shuffle=True, generator=torch.Generator().manual_seed(42))
print(len(loader))
sizes = [len(xb) for xb, yb in loader]
print(sizes[:3], sizes[-1], sum(sizes))

indexed = TensorDataset(X_fit, y_fit, torch.arange(len(X_fit)))
loader = DataLoader(indexed, batch_size=32, shuffle=True, generator=torch.Generator().manual_seed(42))
seen, same = [], []
for xb, yb, idx in loader:
    same.append(torch.equal(xb, X_fit[idx]) and torch.equal(yb, y_fit[idx]))
    seen.append(idx)
seen = torch.cat(seen)
print(sum(same), len(same), torch.equal(seen.sort().values, torch.arange(len(X_fit))))
a = DataLoader(indexed, batch_size=32, shuffle=True, generator=torch.Generator().manual_seed(7))
b = DataLoader(indexed, batch_size=32, shuffle=True, generator=torch.Generator().manual_seed(7))
print(next(iter(a))[2][:3], next(iter(b))[2][:3])
print(next(iter(a))[2][:3])
dropped = DataLoader(dataset, batch_size=32, shuffle=True, drop_last=True, generator=torch.Generator().manual_seed(42))
print(len(dropped), sum(len(xb) for xb, yb in dropped))
model = network()
optimizer = optim.SGD(model.parameters(), lr=0.1)
g = torch.Generator().manual_seed(42)
perm = torch.randperm(len(X_fit), generator=g)
updates = 0
for start in range(0, len(X_fit), 32):
    idx = perm[start:start + 32]
    loss = loss_fn(model(X_fit[idx]), y_fit[idx])
    loss.backward()
    optimizer.step()
    optimizer.zero_grad()
    updates += 1
print(updates, len(idx))
print(f"{validate(model, X_val, y_val):.4f}", f"{score(model, X_val, val_rows)[0]:,.0f}")

model = network()
optimizer = optim.SGD(model.parameters(), lr=0.1)
run(model, optimizer, 54)
print(f"{validate(model, X_val, y_val):.4f}", f"{score(model, X_val, val_rows)[0]:,.0f}")
# 54 updates from slices of 32 after one pass over the rows: 1.3056 and 80,440.
# 54 updates from the full table after 54 passes: 0.5143 and 49,380.
# Per update the full batch wins, per pass over the rows the slices do: one
# pass left the loss at 1.3056 where one full-batch pass left it at 7.9833.
