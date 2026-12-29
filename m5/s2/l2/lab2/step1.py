import time
import torch
from torch import nn
from torch.utils.data import DataLoader, Subset
from torchvision import datasets, models
from sat import weights, train_set, val_set
from image_loop import loss_fn

backbone = models.resnet18(weights=weights)
backbone.fc = nn.Identity()
backbone.eval()

def features(dataset, indices):
    out, labels = [], []
    with torch.no_grad():
        for x, y in DataLoader(Subset(dataset, indices), batch_size=100):
            out.append(backbone(x))
            labels.append(y)
    return torch.cat(out), torch.cat(labels)

def fit(F, Y):
    torch.manual_seed(42)
    head = nn.Linear(512, 10)
    optimizer = torch.optim.Adam(head.parameters(), lr=0.001)
    order = torch.Generator().manual_seed(42)
    for epoch in range(20):
        perm = torch.randperm(len(F), generator=order)
        for i in range(0, len(F), 32):
            idx = perm[i:i + 32]
            loss = loss_fn(head(F[idx]), Y[idx])
            loss.backward()
            optimizer.step()
            optimizer.zero_grad()
    return head

for side in (64, 160, 224):
    ds = datasets.EuroSAT("data", transform=weights.transforms(crop_size=side, resize_size=side))
    start = time.perf_counter()
    F, Y = features(ds, train_set.indices)
    G, Z = features(ds, val_set.indices)
    seconds = time.perf_counter() - start
    head = fit(F, Y)
    with torch.no_grad():
        print(side, f"{seconds:.1f}", f"{(head(G).argmax(dim=1) == Z).float().mean().item():.4f}")
# 224 adds half a point over 160 for about twice the seconds, and 64
# is fastest and loses over two and a half points: at 64 layer4 writes
# 2 by 2 maps, so avgpool averages 4 positions where 160 averages 25.
