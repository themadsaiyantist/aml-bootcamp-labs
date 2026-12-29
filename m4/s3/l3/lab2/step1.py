import time
import numpy as np
import matplotlib.pyplot as plt
import torch
from torch import optim
from torch.utils.data import TensorDataset, DataLoader
from prep_net import X_fit, y_fit, X_val, y_val, val_rows
from train_loop import loss_fn, network, run, validate, score

dataset = TensorDataset(X_fit, y_fit)

def loader_of(batch_size, seed=42):
    g = torch.Generator().manual_seed(seed)
    return DataLoader(dataset, batch_size=batch_size, shuffle=True, generator=g)

# the first optimizer a process builds pays a one-time setup, so one is built before the clock starts
optim.SGD(network().parameters(), lr=0.1)
loader = loader_of(32)
model = network()
optimizer = optim.SGD(model.parameters(), lr=0.1)
train_losses, val_losses, maes, batch_losses = [], [], [], []
start = time.perf_counter()
for epoch in range(1, 31):
    for xb, yb in loader:
        loss = loss_fn(model(xb), yb)
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()
        batch_losses.append(loss.item())
    train_losses.append(validate(model, X_fit, y_fit))
    val_losses.append(validate(model, X_val, y_val))
    maes.append(score(model, X_val, val_rows)[0])
    if epoch in (1, 10, 30):
        print(epoch, f"{train_losses[-1]:.4f}", f"{val_losses[-1]:.4f}", f"{maes[-1]:,.0f}")
seconds = time.perf_counter() - start
lowest = int(np.argmin(val_losses))
print(lowest + 1, f"{val_losses[lowest]:.4f}", f"{maes[lowest]:,.0f}")
print(len(batch_losses), f"{batch_losses[-1]:.4f}", f"{train_losses[-1]:.4f}")
last = batch_losses[-54:]
print(" ".join(f"{b:.3f}" for b in last[:5]), f"{last[-1]:.3f}")
print(f"{min(last):.3f} {max(last):.3f} {np.mean(last):.4f} {np.std(last):.4f}")
print(f"{len(batch_losses)} updates in {seconds:.2f} s")
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(range(1, 1621), batch_losses, label="one batch, before its update")
ax.plot(range(54, 1621, 54), train_losses, label="all fit rows, after the epoch")
ax.plot(range(54, 1621, 54), val_losses, label="validation rows, after the epoch")
ax.set_yscale("log")
ax.set_xlabel("Update")
ax.set_ylabel("Mean squared error, price in hundreds of thousands")
ax.set_title("Batches of 32 on the listings network, 30 epochs")
ax.legend()
fig.savefig("batch32_curve.png", dpi=150, bbox_inches="tight")
print(len(ax.lines), [len(line.get_ydata()) for line in ax.lines])
print(int(np.argmin(ax.lines[2].get_ydata())) + 1)
plt.close(fig)

start = time.perf_counter()
model = network()
optimizer = optim.SGD(model.parameters(), lr=0.1)
run(model, optimizer, 500)
seconds = time.perf_counter() - start
print(f"{validate(model, X_val, y_val):.4f}", f"{score(model, X_val, val_rows)[0]:,.0f}", f"500 updates in {seconds:.2f} s")

for seed in (0, 1):
    loader = loader_of(32, seed=seed)
    model = network()
    optimizer = optim.SGD(model.parameters(), lr=0.1)
    for epoch in range(30):
        for xb, yb in loader:
            loss = loss_fn(model(xb), yb)
            loss.backward()
            optimizer.step()
            optimizer.zero_grad()
    print(seed, f"{validate(model, X_val, y_val):.4f}", f"{score(model, X_val, val_rows)[0]:,.0f}")
# Three orders at 32 end between 0.4608 and 0.6010 at epoch 30, the full
# batch's 500 updates end at 0.4442 in under half the seconds, and every
# run's validation loss sits far under the 16.9906 of the seeded start.
