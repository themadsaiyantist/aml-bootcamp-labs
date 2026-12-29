import os
import torch
import torchvision
from fashion import test_set

print(torchvision.__version__, len(test_set))
print(torch.bincount(test_set.targets))
first8 = test_set.targets[:8]
print(first8)
print([test_set.classes[i] for i in first8.tolist()])

item = test_set[0]
image, label = item
print(type(item).__name__, len(item))
print(image.shape, image.dtype, image.min().item(), image.max().item())
print(type(label).__name__, label, test_set.classes[label])
raw = test_set.data[0]
print(raw.shape, raw.dtype, raw.max().item())
print(raw[14, 10:16])
print(image[0, 14, 10:16])
everything = torch.stack([test_set[i][0] for i in range(len(test_set))])
print(everything.shape, everything.dtype)
print(torch.equal(everything, test_set.data.unsqueeze(1) / 255))

folder = "data/FashionMNIST/raw"
for name in sorted(os.listdir(folder)):
    if name.startswith("t10k"):
        print(name, os.path.getsize(f"{folder}/{name}"))
print(test_set.data.numel() * test_set.data.element_size())
