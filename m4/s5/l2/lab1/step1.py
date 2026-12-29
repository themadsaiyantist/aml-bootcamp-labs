import math
import torch
from torch import nn
from fashion import val_loader

images, labels = next(iter(val_loader))
print(images.shape, labels.shape)
flat = images.flatten(1)
same = torch.equal(flat, nn.Flatten()(images)) and torch.equal(flat, images.view(len(images), -1))
print(flat.shape, same)
print(torch.equal(flat[0, 392:420], images[0, 0, 14]))
try:
    nn.Linear(784, 256)(images)
except RuntimeError as err:
    print(err)

torch.manual_seed(42)
wide = nn.Sequential(nn.Flatten(), nn.Linear(784, 256), nn.ReLU(), nn.Linear(256, 10))
for name, p in wide.named_parameters():
    print(name, tuple(p.shape), p.numel())
total = sum(p.numel() for p in wide.parameters())
print(total, round(100 * wide[1].weight.numel() / total, 1))
with torch.no_grad():
    logits = wide(images)
probs = torch.softmax(logits, dim=1)
loss = nn.CrossEntropyLoss()(logits, labels)
print(f"{loss.item():.4f}", f"{math.log(10):.4f}")
print(f"{probs.min().item():.4f}", f"{probs.max().item():.4f}")
calls = logits.argmax(dim=1)
print([(calls == k).sum().item() for k in range(10)])
print(f"{(calls == labels).float().mean().item():.4f}")
