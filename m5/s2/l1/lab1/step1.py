import torch
from torch import nn
from torchvision import models
from torchvision.models import ResNet18_Weights
from torchvision.models.resnet import BasicBlock

model = models.resnet18(weights=ResNet18_Weights.IMAGENET1K_V1)
model.eval()
total = sum(p.numel() for p in model.parameters())
for name in ("conv1", "layer1", "layer2", "layer3", "layer4", "fc"):
    n = sum(p.numel() for p in getattr(model, name).parameters())
    print(name, n, f"{100 * n / total:.1f}")
print(sum(isinstance(m, BasicBlock) for m in model.modules()), sum(isinstance(m, nn.Conv2d) for m in model.modules()))
print(sum(p.numel() for p in model.layer2[0].downsample.parameters()))
# 8 blocks of 2 convolutions, the stem's conv1 and fc make the 18
# layers, and the 3 downsample convolutions are the other 3 of 20.
torch.manual_seed(42)
x = torch.randn(1, 128, 20, 20)
b = model.layer3[0]
with torch.no_grad():
    path = b.bn2(b.conv2(b.relu(b.bn1(b.conv1(x)))))
    short = b.downsample(x)
    print(path.shape, short.shape, torch.allclose(b(x), torch.relu(path + short), atol=1e-5))
