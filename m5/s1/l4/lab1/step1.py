import torch
import torch.nn.functional as F
from torchvision import datasets, transforms
from fashion import test_set, test_loader
from cnn import cnn

wide = transforms.Compose([transforms.RandomCrop(28, padding=4), transforms.ToTensor()])
far = datasets.FashionMNIST("data", train=True, download=True, transform=wide)
image = far.data[0].float().unsqueeze(0) / 255

def place(x, dy, dx, pad):
    padded = F.pad(x, (pad, pad, pad, pad))
    n = 28 + 2 * pad
    return padded[..., pad - dy:n - pad - dy, pad - dx:n - pad - dx]

def offset(read, pad):
    for dy in range(-pad, pad + 1):
        for dx in range(-pad, pad + 1):
            if torch.equal(place(image, dy, dx, pad), read):
                return dy, dx

torch.manual_seed(42)
print([offset(far[0][0], 4) for _ in range(10)], far[0][1])
# 9 rows by 9 columns, 81 placements, each read moving the boot
# up to 4 pixels in each direction, (-4, 4) among the ten here.
model = cnn()
model.load_state_dict(torch.load("fashion_cnn.pt", weights_only=True))
model.eval()
batches = list(test_loader)
labels = test_set.targets
with torch.no_grad():
    pred = torch.cat([model(x) for x, y in batches]).argmax(dim=1)
    mirrored = torch.cat([model(x.flip(3)) for x, y in batches]).argmax(dim=1)
for k, name in enumerate(test_set.classes):
    mine = labels == k
    print(name, f"{(pred[mine] == k).float().mean().item():.3f}", f"{(mirrored[mine] == k).float().mean().item():.3f}")
# Within two points: every class but the shoes, T-shirts losing most.
# Broken: the three shoes, every one of which faces the same way.
