import copy
import torch
from torch import optim
from torch.utils.data import DataLoader, Subset
from torchvision import datasets, transforms
from fashion import train_set, val_set, val_loader, test_loader
from image_loop import accuracy, train_epoch
from cnn import cnn

wide = transforms.Compose([transforms.RandomCrop(28, padding=4), transforms.ToTensor()])
far = datasets.FashionMNIST("data", train=True, download=True, transform=wide)
far_set = Subset(far, train_set.indices)
far_loader = DataLoader(far_set, batch_size=64, shuffle=True, generator=torch.Generator().manual_seed(42))
first = val_set[0][0]
print(torch.equal(val_set[0][0], first), far_set.indices == train_set.indices)
model = cnn()
optimizer = optim.Adam(model.parameters(), lr=0.001)
best_acc, best_epoch, best_state = 0.0, 0, None
for epoch in range(1, 4):
    train_loss = train_epoch(model, optimizer, far_loader)
    val_acc = accuracy(model, val_loader)
    print(epoch, f"{train_loss:.4f}", f"{val_acc:.4f}")
    if val_acc > best_acc:
        best_acc, best_epoch, best_state = val_acc, epoch, copy.deepcopy(model.state_dict())
model.load_state_dict(best_state)
print(best_epoch, f"{best_acc:.4f}")
narrow = cnn()
narrow.load_state_dict(torch.load("fashion_cnn_aug.pt", weights_only=True))
batches = list(test_loader)
for pixels in (2, 4, 6):
    moved = [(torch.roll(x, shifts=pixels, dims=3), y) for x, y in batches]
    print(pixels, f"{accuracy(model, moved):.4f}", f"{accuracy(narrow, moved):.4f}")
# The padding of 4 holds 0.6948 at four pixels and 0.3360 at six,
# against 0.4674 and 0.1749, and pays two points at two pixels and
# about four on the validation images in place, after three epochs.
