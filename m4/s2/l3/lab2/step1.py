import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import torch
from torch import nn, optim
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

listings = pd.read_csv("listings.csv")
distance = listings["distance_km"].to_numpy()
price = listings["price"].to_numpy()
distance_train, distance_test, price_train, price_test = train_test_split(
    distance, price, test_size=0.2, random_state=42
)
distance_fit, distance_val, price_fit, price_val = train_test_split(
    distance_train, price_train, test_size=0.25, random_state=42
)
fit_tensor = torch.tensor(distance_fit, dtype=torch.float32)
mean, sd = fit_tensor.mean(), fit_tensor.std(correction=0)
print(round(mean.item(), 2), round(sd.item(), 4))

def to_tensors(distance_rows, price_rows):
    z = (torch.tensor(distance_rows, dtype=torch.float32) - mean) / sd
    y = torch.tensor(price_rows, dtype=torch.float32)
    return z.unsqueeze(1), y.unsqueeze(1)

X_fit, y_fit = to_tensors(distance_fit, price_fit)
X_val, y_val = to_tensors(distance_val, price_val)
X_test, y_test = to_tensors(distance_test, price_test)

loss_fn = nn.MSELoss()
baseline = loss_fn(torch.full_like(y_val, y_fit.mean().item()), y_val)
print(f"{baseline.item():.4e}")

def validate(model, X, y):
    model.eval()
    with torch.no_grad():
        loss = loss_fn(model(X), y)
    model.train()
    return loss.item()

torch.manual_seed(42)
model = nn.Linear(1, 1)
optimizer = optim.SGD(model.parameters(), lr=0.1)
train_losses, val_losses = [], []
for epoch in range(1, 201):
    loss = loss_fn(model(X_fit), y_fit)
    loss.backward()
    optimizer.step()
    optimizer.zero_grad()
    train_losses.append(loss.item())
    val_losses.append(validate(model, X_val, y_val))
    if epoch in (1, 10, 20, 50, 200):
        print(epoch, f"{train_losses[-1]:.4e}", f"{val_losses[-1]:.4e}")

lowest = int(np.argmin(val_losses))
print(lowest + 1, f"{val_losses[lowest]:.4e}")
below = [epoch + 1 for epoch, v in enumerate(val_losses) if v < baseline.item()]
print(below[0], len(below))
print(all(v < t for v, t in zip(val_losses, train_losses)))
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(range(1, 201), train_losses, label="fit rows")
ax.plot(range(1, 201), val_losses, label="validation rows")
ax.axhline(baseline.item(), color="black", linestyle="--", label="baseline")
ax.set_yscale("log")
ax.set_xlabel("Epoch")
ax.set_ylabel("Mean squared error")
ax.set_title("Price on standardized distance, one neuron")
ax.legend()
fig.savefig("distance_curve.png", dpi=150, bbox_inches="tight")
print(len(ax.lines), len(ax.lines[1].get_ydata()))
print(int(np.argmin(ax.lines[1].get_ydata())) + 1)
plt.close(fig)

model.eval()
with torch.no_grad():
    test_pred = model(X_test).squeeze(1).numpy()
print(f"{mean_absolute_error(price_test, test_pred):,.0f}")
print(round(r2_score(price_test, test_pred), 3))
w_km = model.weight.item() / sd.item()
b_km = model.bias.item() - w_km * mean.item()
solve = LinearRegression().fit(distance_fit.reshape(-1, 1), price_fit)
print(round(w_km), round(solve.coef_[0]))
print(round(b_km), round(solve.intercept_))
solve_pred = solve.predict(distance_test.reshape(-1, 1))
print(f"{mean_absolute_error(price_test, solve_pred):,.0f}")
print(round(r2_score(price_test, solve_pred), 3))
print(f"{price_test.mean():,.0f}", f"{price_fit.mean():,.0f}")
# The validation loss crossed below the baseline at epoch 23 and
# settled 0.07 percent under it, the test R² is -0.001, and both
# curves flattened by epoch 50: the loop works and the distance
# alone prices a listing no better than the fit rows' mean does.
