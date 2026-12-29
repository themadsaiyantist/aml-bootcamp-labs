import matplotlib.pyplot as plt
import torch
from torchvision import transforms
from fashion import train_full, train_set, val_set, val_loader

images, labels = next(iter(val_loader))
print(images.shape, images.dtype, labels.shape, labels.dtype)
print(labels[:10])

fig, axes = plt.subplots(2, 5, figsize=(10, 4.5))
for ax, image, label in zip(axes.ravel(), images[:10], labels[:10]):
    ax.imshow(image.squeeze(0), cmap="gray")
    ax.set_title(train_full.classes[label])
    ax.axis("off")
fig.savefig("val_first10.png", dpi=150, bbox_inches="tight")
print(sum(len(ax.images) for ax in axes.ravel()))
print([ax.get_title() for ax in axes.ravel()][:5])
plt.close(fig)
fit = train_full.data[train_set.indices].double() / 255
mean, std = fit.mean().item(), fit.std().item()
print(f"{mean:.4f} {std:.4f}")
normalize = transforms.Normalize((round(mean, 4),), (round(std, 4),))
batch = normalize(images)
print(round(images.mean().item(), 4), round(images.std().item(), 4))
print(round(batch.mean().item(), 4), round(batch.std().item(), 4))
print(round(batch.min().item(), 4), round(batch.max().item(), 4))

counts = torch.zeros(10, dtype=torch.int64)
batches = seen = 0
for xb, yb in val_loader:
    counts += torch.bincount(yb, minlength=10)
    batches += 1
    seen += len(yb)
print(batches, len(yb), seen)
print(counts)
print(torch.equal(counts, torch.bincount(train_full.targets[val_set.indices])))
