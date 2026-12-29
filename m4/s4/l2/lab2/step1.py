import numpy as np
import torch
from torch import nn, optim
from prep_net import X_val, y_val
from train_loop import network, validate
from slice_loop import X_slice, y_slice, fit
from stopping import early_stop

def narrow(p):
    if p == 0:
        return network(128)
    torch.manual_seed(42)
    return nn.Sequential(nn.Linear(18, 128), nn.ReLU(), nn.Dropout(p), nn.Linear(128, 1))

for p, decay in ((0, 0.0), (0.5, 0.0), (0, 0.1), (0.5, 0.1)):
    model = narrow(p)
    optimizer = optim.SGD(model.parameters(), lr=0.1, weight_decay=decay)
    stopped, best_epoch, best_loss = early_stop(model, optimizer, X_slice, y_slice, 50, 3000)
    print(p, decay, stopped, best_epoch, f"{best_loss:.4f}", f"{validate(model, X_val, y_val):.4f}")
model = narrow(0.5)
optimizer = optim.SGD(model.parameters(), lr=0.1, weight_decay=0.1)
train_losses, val_losses = fit(model, optimizer, X_slice, y_slice, 3000)
end, lowest = val_losses[-100:], int(np.argmin(val_losses))
print(f"{train_losses[-1]:.4f}", f"{val_losses[-1]:.4f}", f"{min(end):.4f}", f"{max(end):.4f}", f"{val_losses[lowest]:.4f}", lowest + 1)
for patience in (100, 200, 500):
    model = narrow(0.5)
    optimizer = optim.SGD(model.parameters(), lr=0.1, weight_decay=0.1)
    stopped, best_epoch, best_loss = early_stop(model, optimizer, X_slice, y_slice, patience, 3000)
    print(patience, stopped, best_epoch, f"{best_loss:.4f}")
# Both tools at patience 500, 0.6641 at epoch 1101, when 1,601 epochs are affordable,
# and both tools at patience 50, 0.7055 after 75 epochs, when they are not.
