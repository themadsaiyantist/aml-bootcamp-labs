import torch
from torch import nn
from fashion import test_loader, test_set
from trained import network

sneaker = test_set[9][0].unsqueeze(0)
with torch.no_grad():
    for pixels in range(4):
        logits = network(torch.roll(sneaker, shifts=pixels, dims=2))
        probs = torch.softmax(logits, dim=1)
        print(pixels, test_set.classes[probs.argmax().item()], round(probs.max().item(), 3))

batches = list(test_loader)
images = torch.cat([x for x, y in batches])
labels = torch.cat([y for x, y in batches])
with torch.no_grad():
    pred = network(images).argmax(dim=1)
    pred_moved = network(torch.roll(images, shifts=3, dims=2)).argmax(dim=1)
for c in (5, 7, 9):
    rows = labels == c
    before = (pred[rows] == c).float().mean().item()
    after = (pred_moved[rows] == c).float().mean().item()
    print(test_set.classes[c], f"{before:.3f}", f"{after:.3f}")
print(torch.bincount(pred_moved[labels == 7], minlength=10))
torch.manual_seed(42)
conv = nn.Conv2d(1, 16, kernel_size=5)
print(conv)
for name, p in conv.named_parameters():
    print(name, tuple(p.shape), p.numel())
moved = torch.roll(sneaker, shifts=2, dims=2)
with torch.no_grad():
    maps = conv(sneaker)
    maps_moved = conv(moved)
print(maps.shape)
window = sneaker[0, 0, 12:17, 9:14]
by_hand = (conv.weight[3, 0] * window).sum() + conv.bias[3]
print(round(by_hand.item(), 4), round(maps[0, 3, 12, 9].item(), 4))
print(torch.allclose(maps_moved[:, :, 2:], maps[:, :, :-2]))
print(torch.allclose(maps_moved, torch.roll(maps, shifts=2, dims=2)))
print((sneaker[0, 0, :2] > 0).any().item(), (sneaker[0, 0, -2:] > 0).any().item())
for side in (28, 56, 112):
    first = nn.Linear(side * side, 128)
    out = side - 4
    params = sum(p.numel() for p in conv.parameters())
    print(side, first.weight.numel(), params, out * out * 16 * 25)
# A 128-unit first layer's weights, which are also its multiplications
# per image, grow with the pixels, the 416 parameters stay put, and the
# convolution's 230,400 multiplications already pass the 100,352.
