import numpy as np
import torch
from torch import nn, optim
from prep_net import X_val, y_val
from train_loop import loss_fn, network, validate
from slice_loop import X_slice, y_slice, fit

torch.manual_seed(42)
drop = nn.Dropout(0.3)
ones = torch.ones(10)
print(drop(ones))
print(drop(ones))
drop.eval()
print(drop(ones))
print(round(1 / (1 - 0.3), 4), round(1 / (1 - 0.7), 4))
for p in (0.3, 0.7):
    torch.manual_seed(42)
    model = nn.Sequential(nn.Linear(18, 512), nn.ReLU(), nn.Dropout(p), nn.Linear(512, 1))
    plain = network(512)
    print(p, all(torch.equal(a, b) for a, b in zip(model.parameters(), plain.parameters())))
    optimizer = optim.SGD(model.parameters(), lr=0.1)
    train_losses, val_losses = fit(model, optimizer, X_slice, y_slice, 3000)
    end, lowest = val_losses[-100:], int(np.argmin(val_losses))
    print(f"{train_losses[-1]:.4f}", f"{val_losses[-1]:.4f}", f"{min(end):.4f}", f"{max(end):.4f}", f"{val_losses[lowest]:.4f}", lowest + 1)
    print(f"{validate(model, X_slice, y_slice):.4f}", f"{validate(model, X_val, y_val):.4f}")
    with torch.no_grad():
        print([f"{loss_fn(model(X_val), y_val).item():.4f}" for _ in range(3)])
# On the lowest validation loss the rates rank 0.3, 0.2, 0.7, 0.5: 0.6818, 0.7113,
# 0.7510, 0.7583. On the end they do not rank at all, every band overlapping the others.
