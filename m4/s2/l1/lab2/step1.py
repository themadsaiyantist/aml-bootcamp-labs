import numpy as np
import pandas as pd
import torch
from sklearn.linear_model import LinearRegression

listings = pd.read_csv("listings.csv")
rooms = torch.tensor(listings["rooms"].to_numpy(), dtype=torch.float32)
price = torch.tensor(listings["price"].to_numpy(), dtype=torch.float32)
mean = rooms.mean()
sd = rooms.std(correction=0)
zr = (rooms - mean) / sd

def descend(lr, epochs, clear=True):
    w = torch.tensor(0.0, requires_grad=True)
    b = torch.tensor(0.0, requires_grad=True)
    losses = []
    for epoch in range(epochs):
        loss = ((price - (w * zr + b)) ** 2).mean()
        loss.backward()
        with torch.no_grad():
            w -= lr * w.grad
            b -= lr * b.grad
        if clear:
            w.grad, b.grad = None, None
        losses.append(loss.item())
    return w, b, losses

print("lr    epoch 1    epoch 2    epoch 10   epoch 20   w after 20")
for lr in [0.01, 0.1, 0.5, 1.0]:
    w, b, losses = descend(lr, 20)
    print(f"{lr:<5} {losses[0]:.4e} {losses[1]:.4e} {losses[9]:.4e} {losses[19]:.4e} {w.item():,.0f}")
# 0.01 crawls, 0.1 fits, 0.5 lands in one step, since mean(zr ** 2)
# is 1 here too, and 1.0 stands still, jumping across the bottom.
w, b, losses = descend(0.1, 20, clear=False)
for epoch in [1, 2, 5, 10, 15, 20]:
    print(epoch, f"{losses[epoch - 1]:.4e}")
print(round(w.item()), f"{w.grad.item():.4e}")
# Without the clearing, .grad holds the sum of every gradient so far
# and each step moves by that sum, so w overshoots the bottom at
# 132,899, swings back past it, and the loss bounces instead of settling.
w, b, losses = descend(0.1, 100)
with torch.no_grad():
    per_room = w / sd
    intercept = b - w * mean / sd
    three = (torch.tensor([3.0]) - mean) / sd
    print(round(per_room.item()))      # 77791
    print(round(intercept.item()))     # 103178
    print(torch.round(w * three + b))  # tensor([336552.])
model = LinearRegression().fit(listings[["rooms"]], listings["price"])
# 77791 103178
print(round(model.coef_[0]), round(model.intercept_))
# [336552.]
print(np.round(model.predict(pd.DataFrame({"rooms": [3.0]}))))
