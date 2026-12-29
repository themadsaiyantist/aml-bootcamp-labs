import numpy as np
import torch
from torch import optim
from train_loop import network, run

rates = [0.0001, 0.001, 0.01, 0.1, 1.0]
optimizers = (("SGD", optim.SGD), ("Adam", optim.Adam))
fresh = {}
for name, optimizer_class in optimizers:
    for lr in rates:
        model = network()
        train_losses, val_losses = run(model, optimizer_class(model.parameters(), lr=lr), 200)
        fresh[(name, lr)] = val_losses[-1]

shared = {}
for name, optimizer_class in optimizers:
    model = network()
    for lr in rates:
        train_losses, val_losses = run(model, optimizer_class(model.parameters(), lr=lr), 200)
        shared[(name, lr)] = val_losses[-1]

for key in fresh:
    print(f"{key[0]:>4} {key[1]:>6} {fresh[key]:>9.4f} {shared[key]:>9.4f}")
# Below the fresh number: SGD at 0.001, 0.01 and 0.1, Adam at 0.001 and 0.1.
# A shared number is the network after every earlier rate's 200 epochs plus
# 200 at this one, so SGD's 0.4468 at 0.1 is an 800-epoch fit, not 0.1's.
heavy = {}
for lr in rates:
    model = network()
    optimizer = optim.SGD(model.parameters(), lr=lr, momentum=0.9)
    train_losses, val_losses = run(model, optimizer, 200)
    heavy[lr] = val_losses
for lr in rates:
    lowest = int(np.nanargmin(heavy[lr]))
    plain = fresh[("SGD", lr)]
    print(f"{lr:>6} {plain:>9.4f} {heavy[lr][-1]:>9.4f} {heavy[lr][lowest]:>9.4f} {lowest + 1:>4}")
finite = {lr: heavy[lr][-1] for lr in rates if np.isfinite(heavy[lr][-1])}
best = min(finite, key=finite.get)
print(best, f"{finite[best]:.4f}")
# Momentum's best on the grid, 0.01 at 0.4639, sits above plain SGD's best,
# 0.1 at 0.4509: the buffer buys a smaller rate the distance a larger one
# covers alone.
