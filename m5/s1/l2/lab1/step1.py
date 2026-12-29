import torch
from torch import nn
from fashion import train_loader

grid = torch.arange(36.0).view(1, 1, 6, 6)
print(nn.MaxPool2d(2)(grid)[0, 0])
print(nn.AvgPool2d(3)(grid)[0, 0])
print(nn.MaxPool2d(3)(torch.zeros(1, 1, 28, 28)).shape)
# The grid grows left to right and top to bottom, so in every
# block the largest value is the one furthest right and lowest.
torch.manual_seed(42)
conv = nn.Conv2d(1, 4, kernel_size=3, padding=1)
bn = nn.BatchNorm2d(4)
means = []
for i, (x, y) in enumerate(train_loader):
    with torch.no_grad():
        maps = conv(x)
        bn(maps)
    means.append(maps.mean(dim=(0, 2, 3)))
    if i == 2:
        break
running = torch.zeros(4)
for m in means:
    running = 0.9 * running + 0.1 * m
print(bn.num_batches_tracked, bn.running_mean.round(decimals=4))
print(torch.allclose(bn.running_mean, running))
