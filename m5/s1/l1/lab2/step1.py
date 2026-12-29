import torch
import torch.nn.functional as F
from torch import nn, optim
from fashion import train_full, train_set

image = train_full[0][0].unsqueeze(0)

def field(stack, row, col):
    x = image.clone().requires_grad_(True)
    stack(x)[0, 0, row, col].backward()
    lit = x.grad[0, 0] != 0
    rows = lit.any(dim=1).nonzero().flatten()
    cols = lit.any(dim=0).nonzero().flatten()
    return rows.min().item(), rows.max().item(), cols.min().item(), cols.max().item()

torch.manual_seed(42)
stack = nn.Sequential(nn.Conv2d(1, 1, 5, padding=2), nn.Conv2d(1, 1, 3, stride=2, padding=1), nn.Conv2d(1, 1, 3, padding=1))
print(stack(image).shape, field(stack, 7, 7))
# 5 from the first layer, + 2 * 1 from the second, + 2 * 2 from the
# third, which steps over the second's halved map: 11, rows 9 to 19.
images = torch.stack([train_set[i][0] for i in range(512)])
vertical = torch.tensor([[-1.0, 0.0, 1.0]] * 3).view(1, 1, 3, 3)
# two filters of one channel each, (2, 1, 3, 3)
both = torch.cat([vertical, vertical.transpose(2, 3)])
target = F.conv2d(images, both)  # two channels
torch.manual_seed(42)
learner = nn.Conv2d(1, 2, kernel_size=3, bias=False)
loss_fn = nn.MSELoss()
optimizer = optim.Adam(learner.parameters(), lr=0.05)
for step in range(1000):
    loss = loss_fn(learner(images), target)
    if step in (0, 100, 999):
        print(step, f"{loss.item():.4f}")
    loss.backward()
    optimizer.step()
    optimizer.zero_grad()
print(learner.weight.detach().round(decimals=2))
print(torch.allclose(learner.weight, both, atol=0.01))
