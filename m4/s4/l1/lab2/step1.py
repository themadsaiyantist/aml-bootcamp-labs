import numpy as np
import torch
from torch import optim
from train_loop import network, loss_fn
from slice_loop import X_slice, y_slice, fit

def norm(model):
    return sum(p.pow(2).sum() for p in model.parameters()).sqrt().item()

model = network(128)
optimizer = optim.SGD(model.parameters(), lr=0.1, weight_decay=0.01)
before = [p.detach().clone() for p in model.parameters()]
loss = loss_fn(model(X_slice), y_slice)
loss.backward()
grads = [p.grad.clone() for p in model.parameters()]
optimizer.step()
optimizer.zero_grad()
by_hand = [(1 - 0.1 * 0.01) * b - 0.1 * g for b, g in zip(before, grads)]
print(all(torch.allclose(p, h) for p, h in zip(model.parameters(), by_hand)))

print(f"{norm(network(128)):.2f}")
for wd in (0, 0.001, 0.01, 0.1, 1.0):
    model = network(128)
    optimizer = optim.SGD(model.parameters(), lr=0.1, weight_decay=wd)
    train_losses, val_losses = fit(model, optimizer, X_slice, y_slice, 3000)
    lowest = int(np.argmin(val_losses))
    print(wd, f"{train_losses[-1]:.4f}", f"{val_losses[-1]:.4f}", lowest + 1, f"{val_losses[lowest]:.4f}", f"{norm(model):.2f}", [round(v, 4) for v in val_losses[-2:]])
# 0.1 for 128 units, on the lowest validation loss, 0.7109, the
# lowest of the five, with the end down from 3.5977 to 0.8329, far
# past the swing. Beside the Theory's 512 units at 0.1, the ends differ
# by less than either swing and 512 units sit lower at the lowest
# point, 0.6933.
