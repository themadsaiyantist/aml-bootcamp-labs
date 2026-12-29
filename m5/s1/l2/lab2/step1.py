import torch
from torch import nn
from fashion import train_loader, val_set
from blocks import conv_block

val = torch.stack([val_set[i][0] for i in range(127)])
torch.manual_seed(42)
fresh = conv_block(1, 8)
fresh.eval()
with torch.no_grad():
    raw = fresh[0](val[:1])
    normed = fresh[1](raw)
print(torch.allclose(normed, raw / (1 + fresh[1].eps) ** 0.5))
# With a running mean of 0, a running variance of 1, a weight of 1
# and a bias of 0, an untrained BatchNorm in evaluation mode divides
# by sqrt(1 + eps) and otherwise passes its input through.
torch.manual_seed(42)
body = nn.Sequential(conv_block(1, 8), conv_block(8, 16), conv_block(16, 32))
x, y = next(iter(train_loader))
h = x
for block in body:
    h = block(h)
    params = sum(p.numel() for p in block.parameters())
    print(tuple(h.shape), params, sum(b.numel() for b in block.buffers()))
batch_a = val[:64]
batch_b = torch.cat([val[:1], val[64:127]])
with torch.no_grad():
    gap = (body(batch_a)[0] - body(batch_b)[0]).abs().max().item()
print(round(gap, 4))
body.eval()
with torch.no_grad():
    same = torch.allclose(body(batch_a)[0], body(batch_b)[0])
print(same, body[0][1].num_batches_tracked)
