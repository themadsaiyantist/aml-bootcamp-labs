import torch
from fashion import test_set, test_loader
from image_loop import accuracy
from trained import network
from cnn import cnn

model = cnn()
model.load_state_dict(torch.load("fashion_cnn.pt", weights_only=True))
model.eval()
batches = list(test_loader)
for pixels in (1, 2, 3, 4):
    moved = [(torch.roll(x, shifts=pixels, dims=2), y) for x, y in batches]
    print(pixels, f"{accuracy(model, moved):.4f}", f"{accuracy(network, moved):.4f}")
labels = test_set.targets
model.eval()
with torch.no_grad():
    pred = torch.cat([model(x) for x, y in batches]).argmax(dim=1)
    pred2 = torch.cat([model(torch.roll(x, shifts=2, dims=3)) for x, y in batches]).argmax(dim=1)
rows = []
for k, name in enumerate(test_set.classes):
    mine = labels == k
    before, after = (pred[mine] == k).float().mean().item(), (pred2[mine] == k).float().mean().item()
    rows.append((after - before, name, before, after))
for change, name, before, after in sorted(rows)[:3]:
    print(name, f"{before:.3f}", f"{after:.3f}")
def slide(x, pixels):
    out = torch.zeros_like(x)
    out[..., pixels:] = x[..., :-pixels]
    return out

images = torch.cat([x for x, y in batches])
model.eval()
with torch.no_grad():
    maps = model[:2](images)
    moved = model[:2](slide(images, 8))
print(round((moved[..., 2:] - maps[..., :-2]).abs().mean().item(), 4), round((moved - maps).abs().mean().item(), 4))
print(f"{accuracy(model, [(slide(x, 8), y) for x, y in batches]):.4f}")
# Eight pixels are two of the body's columns. Two columns over, the
# maps differ by 0.0677 against 0.5774 in place: they moved with the
# garments, and the head scored the moved images 0.1804.
