import time
import numpy as np
import matplotlib.pyplot as plt
import torch
from torch import nn, optim
from sklearn.metrics import accuracy_score, roc_auc_score
from sold_prep import X_fit, y_fit, X_val, y_val, X_test, y_test

print(X_fit.shape, y_fit.shape, round(y_val.mean().item(), 3), round(y_test.mean().item(), 3))

bce = nn.BCEWithLogitsLoss()

def classifier():
    torch.manual_seed(42)
    return nn.Sequential(nn.Linear(19, 32), nn.ReLU(), nn.Linear(32, 1))

def validate_bce(model, X, y):
    model.eval()
    with torch.no_grad():
        loss = bce(model(X), y)
    model.train()
    return loss.item()

def run_classifier(model, optimizer, epochs=200):
    train_losses, val_losses = [], []
    for epoch in range(epochs):
        loss = bce(model(X_fit), y_fit)
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()
        train_losses.append(loss.item())
        val_losses.append(validate_bce(model, X_val, y_val))
    return train_losses, val_losses

rates = [0.0001, 0.001, 0.01, 0.1, 1.0]
results = {}
start = time.perf_counter()
for name, optimizer_class in (("SGD", optim.SGD), ("Adam", optim.Adam)):
    for lr in rates:
        model = classifier()
        optimizer = optimizer_class(model.parameters(), lr=lr)
        train_losses, val_losses = run_classifier(model, optimizer)
        results[(name, lr)] = (model, train_losses, val_losses)
print(f"{time.perf_counter() - start:.2f}")
for (name, lr), (model, train_losses, val_losses) in results.items():
    lowest = int(np.nanargmin(val_losses))
    row = [train_losses[-1], val_losses[-1], val_losses[lowest]]
    print(f"{name:>4} {lr:>6}", " ".join(f"{v:8.4f}" for v in row), lowest + 1)
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
for ax, name in zip(axes, ("SGD", "Adam")):
    for lr in rates:
        ax.plot(range(1, 201), results[(name, lr)][2], label=f"lr={lr}")
    ax.set_yscale("log")
    ax.set_xlabel("Epoch")
    ax.set_ylabel("Validation binary cross-entropy")
    ax.set_title(name)
    ax.legend()
fig.savefig("classifier_sweep.png", dpi=150, bbox_inches="tight")
print(len(axes[0].lines), len(axes[1].lines))
print(int(np.argmin(axes[1].lines[3].get_ydata())) + 1)
plt.close(fig)

finals = {key: val_losses[-1] for key, (model, train_losses, val_losses) in results.items()}
best = min(finals, key=finals.get)
print(best, f"{finals[best]:.4f}")

def probabilities(model, X):
    model.eval()
    with torch.no_grad():
        prob = torch.sigmoid(model(X)).squeeze(1).numpy()
    model.train()
    return prob

chosen = results[best][0]
prob_val = probabilities(chosen, X_val)
truth_val = y_val.squeeze(1).numpy()
print(round(roc_auc_score(truth_val, prob_val), 3), round(prob_val.max(), 3), int((prob_val >= 0.5).sum()))
prob_test = probabilities(chosen, X_test)
truth_test = y_test.squeeze(1).numpy()
print(round(accuracy_score(truth_test, prob_test >= 0.5), 3), round(roc_auc_score(truth_test, prob_test), 3))
print(round(1 - truth_test.mean(), 3), int((prob_test >= 0.5).sum()))
# Adam at 0.01, 0.1 and 1.0 turned up while their training losses ended
# lower, 0.1 lowest at epoch 33 and 0.5928 at 200 with the training loss at
# 0.3685. SGD at 1.0 won, the rate the regression sweep could not survive:
# a rate belongs to the loss it was swept on.
