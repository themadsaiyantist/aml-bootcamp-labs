import pickle
import torch
from torch import optim
from prep_net import val_rows, X_val, y_val
from train_loop import loss_fn, network, validate, score
from slice_loop import X_slice, y_slice, fit

model = network(512)
optimizer = optim.SGD(model.parameters(), lr=0.1)
best_loss, val_losses = float("inf"), []
for epoch in range(1, 3001):
    loss = loss_fn(model(X_slice), y_slice)
    loss.backward()
    optimizer.step()
    optimizer.zero_grad()
    val_losses.append(validate(model, X_val, y_val))
    checkpoint = {
        "epoch": epoch,
        "val_loss": val_losses[-1],
        "model": model.state_dict(),
        "optimizer": optimizer.state_dict(),
    }
    torch.save(checkpoint, "slice_latest.pt")
    if val_losses[-1] < best_loss:
        best_loss = val_losses[-1]
        torch.save(checkpoint, "slice_best.pt")

scores = {}
for name in ("slice_latest.pt", "slice_best.pt"):
    saved = torch.load(name, weights_only=True)
    kept = network(512)
    kept.load_state_dict(saved["model"])
    scores[name] = validate(kept, X_val, y_val)
    mae, r2 = score(kept, X_val, val_rows)
    print(name, saved["epoch"], f"{saved['val_loss']:.4f}", f"{scores[name]:.4f}", f"{mae:,.0f}")
print(round(scores["slice_latest.pt"] / scores["slice_best.pt"], 1))
best = torch.load("slice_best.pt", weights_only=True)
resumed = network(512)
resumed.load_state_dict(best["model"])
resumed_optimizer = optim.SGD(resumed.parameters(), lr=0.1)
resumed_optimizer.load_state_dict(best["optimizer"])
again = fit(resumed, resumed_optimizer, X_slice, y_slice, 100)[1]
start = best["epoch"]
print(again == val_losses[start:start + 100], f"{again[-1]:.4f}")

torch.save(resumed, "slice_whole.pt")
try:
    torch.load("slice_whole.pt")
except pickle.UnpicklingError as err:
    print(type(err).__name__)
    for line in str(err).splitlines():
        if "GLOBAL" in line:
            print(line.strip())
