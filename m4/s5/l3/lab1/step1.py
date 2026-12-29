import torch
from torch import nn
from fashion import test_loader, test_set
from image_loop import accuracy
from trained import linear

weight, bias = linear[1].weight, linear[1].bias
print(weight.shape, bias.shape)
trouser, label = test_set[2]
flat = trouser.flatten()
with torch.no_grad():
    logits = linear(trouser.unsqueeze(0))
    by_hand = weight[1] @ flat + bias[1]
print(test_set.classes[label], test_set.classes[logits.argmax().item()])
print(round(by_hand.item(), 4), round(logits[0, 1].item(), 4))
row = weight[1].detach()
print(divmod(int(row.argmax()), 28), round(row.max().item(), 4))
order = torch.randperm(784, generator=torch.Generator().manual_seed(7))
scrambled = nn.Sequential(nn.Flatten(), nn.Linear(784, 10))
scrambled.load_state_dict(linear.state_dict())
with torch.no_grad():
    scrambled[1].weight.copy_(weight[:, order])
batches = list(test_loader)
mixed = [(x.flatten(1)[:, order].view(-1, 1, 28, 28), y) for x, y in batches]
print(f"{accuracy(scrambled, mixed):.4f}", f"{accuracy(linear, mixed):.4f}")

for dims, shifts in ((3, (0, 1, 2, 4, 8)), (2, (1, 2, 4))):
    for pixels in shifts:
        moved = [(torch.roll(x, shifts=pixels, dims=dims), y) for x, y in batches]
        print(dims, pixels, f"{accuracy(linear, moved):.4f}")
def slide(x, pixels):
    out = torch.zeros_like(x)
    out[..., pixels:] = x[..., :-pixels]
    return out

moved = [(slide(x, 2), y) for x, y in batches]
print(f"{accuracy(linear, moved):.4f}")
with torch.no_grad():
    for pixels in range(4):
        out = linear(torch.roll(trouser.unsqueeze(0), shifts=pixels, dims=3))
        print(pixels, test_set.classes[out.argmax().item()])
# The network falls further at two pixels, 0.8677 to 0.4554
# against 0.8372 to 0.4839, and both read one weight per pixel,
# so the fall needs no hidden layer.
