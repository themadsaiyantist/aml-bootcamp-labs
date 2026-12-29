import collections
import torch
from torchvision import datasets, models
from sat import weights, val_loader

raw = datasets.EuroSAT("data", download=True)
img, label = raw[0]
for side in (64, 160, 224):
    t = weights.transforms(crop_size=side, resize_size=side)(img)
    print(side, tuple(t.shape), round(t.mean().item(), 4))
# Resizing interpolates between the same 4,096 pixels, and the
# normalization is the same six numbers, so the mean hardly moves.
model = models.resnet18(weights=weights)
model.eval()
names = weights.meta["categories"]
with torch.no_grad():
    logits = torch.cat([model(xb) for xb, yb in val_loader])
labels = torch.cat([yb for xb, yb in val_loader])
pred = logits.argmax(dim=1)
sea = pred[labels == 9]
print([(names[i], n) for i, n in collections.Counter(sea.tolist()).most_common(3)], len(sea))
print(len(set(pred.tolist())))
