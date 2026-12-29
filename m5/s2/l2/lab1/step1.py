import torch
from torch import nn
from torchvision import models
from sat import weights, train_loader
from image_loop import loss_fn

model = models.resnet18(weights=weights)
for name, p in model.named_parameters():
    p.requires_grad_(name.startswith("layer4"))
torch.manual_seed(42)
model.fc = nn.Linear(512, 10)
print(sum(p.numel() for p in model.parameters() if p.requires_grad))
# layer4's 8,393,728 parameters and the new head's 5,130.
model.eval()
x, y = next(iter(train_loader))
loss_fn(model(x), y).backward()
print(model.layer3[1].conv2.weight.grad is None, model.layer4[0].conv1.weight.grad.shape, model.bn1.num_batches_tracked)
# Evaluation mode reads the running statistics and updates none,
# so the count stays at the 0 a newly built network starts at.
