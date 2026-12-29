import numpy as np
import torch
from torch import optim
from prep_net import val_rows, X_fit, X_val
from train_loop import network, run, score

for width in (16, 64):
    net = network(width)
    for name, p in net.named_parameters():
        print(name, tuple(p.shape), p.numel())
    print(sum(p.numel() for p in net.parameters()))
    optimizer = optim.SGD(net.parameters(), lr=0.1)
    train_losses, val_losses = run(net, optimizer, 500, (1, 100, 500))
    lowest = int(np.argmin(val_losses))
    print(lowest + 1, f"{val_losses[lowest]:.4f}", round(val_losses[-1] / val_losses[lowest], 3))
    mae, r2 = score(net, X_val, val_rows)
    print(f"{mae:,.0f}", round(r2, 3))
    with torch.no_grad():
        rep = net[1](net[0](X_val[:1]))
        share = (net[1](net[0](X_fit)) > 0).float().mean(dim=0)
    print(rep.shape, (rep == 0).sum().item(), round(share.min().item(), 3), round(share.max().item(), 3), (share == 0).sum().item())
# Width 16 at 46,227 and width 64 at 49,183 both trail the Theory's 32 at 45,585 on
# the validation rows, and 64's validation loss turned at epoch 285 and ended 12.4
# percent above its lowest: 32 goes forward, on the validation MAE, seconds beside it.
