import copy
import time
import torch
from torch import nn, optim
from fashion import train_loader, val_loader
from image_loop import accuracy, train_epoch
from blocks import conv_block

def small():
    torch.manual_seed(42)
    return nn.Sequential(conv_block(1, 8), conv_block(8, 16), nn.Flatten(), nn.Linear(16 * 7 * 7, 10))

x, y = next(iter(train_loader))
model = small()
h = x
for layer in model:
    h = layer(h)
    print(type(layer).__name__, tuple(h.shape), sum(p.numel() for p in layer.parameters()))
print(sum(p.numel() for p in model.parameters()))
deeper = nn.Sequential(conv_block(1, 8), conv_block(8, 16), conv_block(16, 32), nn.Flatten(), nn.Linear(16 * 7 * 7, 10))
try:
    deeper(x)
except RuntimeError as err:
    print(err)
# A third block pools 7 to 3 and writes 32 channels, so the head
# reads 32 * 3 * 3 = 288 values and is built as nn.Linear(288, 10).
model = small()
optimizer = optim.Adam(model.parameters(), lr=0.001)
best_acc, best_epoch, best_state = 0.0, 0, None
for epoch in range(1, 4):
    start = time.perf_counter()
    train_loss = train_epoch(model, optimizer, train_loader)
    seconds = time.perf_counter() - start
    val_acc = accuracy(model, val_loader)
    print(epoch, f"{train_loss:.4f}", f"{val_acc:.4f}", f"{seconds:.1f}")
    if val_acc > best_acc:
        best_acc, best_epoch, best_state = val_acc, epoch, copy.deepcopy(model.state_dict())
print(best_epoch, f"{best_acc:.4f}")
# 0.8951 from 9,122 parameters in three epochs: below the CNN's 0.9077
# from 20,538 in five, above the fully connected network's 0.8725
# from 101,770 in five.
