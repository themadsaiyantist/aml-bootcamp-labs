import torch
from torch import nn
from fashion import train_full

def out_size(n, k, s=1, p=0):
    return (n + 2 * p - k) // s + 1

torch.manual_seed(42)
photo = torch.zeros(1, 3, 32, 32)
for k, s, p in ((5, 1, 2), (3, 2, 1), (7, 2, 3), (4, 2, 1), (5, 3, 0)):
    conv = nn.Conv2d(3, 16, kernel_size=k, stride=s, padding=p)
    with torch.no_grad():
        side = conv(photo).shape[-1]
    count = sum(q.numel() for q in conv.parameters())
    print(k, s, p, out_size(32, k, s, p), side, tuple(conv.weight.shape), count)
boot = train_full[0][0]
x = torch.cat([boot, boot.flip(2), boot.transpose(1, 2)]).unsqueeze(0)
print(x.shape)
torch.manual_seed(42)
conv = nn.Conv2d(3, 4, kernel_size=3, stride=2, padding=1)
with torch.no_grad():
    out = conv(x)
    # output (5, 6) reads rows 2*5-1 to 2*5+1 and columns 2*6-1 to 2*6+1
    parts = (conv.weight[2] * x[0, :, 9:12, 11:14]).sum(dim=(1, 2))
    total = parts.sum() + conv.bias[2]
print(out.shape)
print(parts.round(decimals=4), round(total.item(), 4), round(out[0, 2, 5, 6].item(), 4))
