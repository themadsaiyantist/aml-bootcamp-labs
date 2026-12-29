import numpy as np
import torch
from torch import optim
from prep_net import fit_rows, val_rows, X_fit, y_fit, X_val, y_val
from train_loop import network, loss_fn, score
from slice_loop import fit

X_100, y_100 = X_fit[:100], y_fit[:100]
print(X_100.shape, round(y_100.mean().item(), 3))
constant = torch.full_like(y_val, y_100.mean().item())
print(f"{loss_fn(constant, y_val).item():.4f}")
for width in (1, 8, 32, 128, 512):
    model = network(width)
    count = sum(p.numel() for p in model.parameters())
    optimizer = optim.SGD(model.parameters(), lr=0.1)
    train_losses, val_losses = fit(model, optimizer, X_100, y_100, 3000)
    lowest = int(np.argmin(val_losses))
    print(width, count, round(count / 100, 1), f"{train_losses[-1]:.4f}", f"{val_losses[-1]:.4f}", lowest + 1, f"{val_losses[lowest]:.4f}", round(val_losses[-1] / val_losses[lowest], 2))
mae, r2 = score(model, X_100, fit_rows.iloc[:100])
print(f"{mae:,.0f}", round(r2, 3))
mae, r2 = score(model, X_val, val_rows)
print(f"{mae:,.0f}", round(r2, 3))
print([round(v, 4) for v in val_losses[-4:]])
# The gap opens at eight units, 3.48 times the lowest, as on 200 rows.
# From 32 units up the end sits nearer the lowest than on 200 rows,
# 1.72 against 4.3 at 512 units.
