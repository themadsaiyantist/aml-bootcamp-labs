import torch
from torch import nn, optim
from sklearn.metrics import confusion_matrix
from fashion import train_full, train_loader, val_loader
from image_loop import accuracy, train_epoch

torch.manual_seed(42)
narrow = nn.Sequential(nn.Flatten(), nn.Linear(784, 32), nn.ReLU(), nn.Linear(32, 10))
print(sum(p.numel() for p in narrow.parameters()))
optimizer = optim.Adam(narrow.parameters(), lr=0.001)
for epoch in range(1, 6):
    train_loss = train_epoch(narrow, optimizer, train_loader)
    print(epoch, f"{train_loss:.4f}", f"{accuracy(narrow, val_loader):.4f}")

narrow.eval()
outputs, truths = [], []
with torch.no_grad():
    for x, y in val_loader:
        outputs.append(narrow(x))
        truths.append(y)
narrow.train()
pred = torch.cat(outputs).argmax(dim=1)
labels = torch.cat(truths)
print(len(labels), f"{(pred == labels).float().mean().item():.4f}")
names = train_full.classes
for k, name in enumerate(names):
    mine = labels == k
    print(name, mine.sum().item(), f"{(pred[mine] == k).float().mean().item():.3f}")
matrix = confusion_matrix(labels, pred)
off = [(matrix[i, j], names[i], names[j]) for i in range(10) for j in range(10) if i != j]
for count, truth, called in sorted(off, reverse=True)[:4]:
    print(count, truth, "called", called)
calls = [(pred == k).sum().item() for k in range(10)]
print(names[calls.index(max(calls))], max(calls))
# 25,450 parameters, a quarter of the 128-unit network's 101,770,
# called 8,605 validation images right: 95 more than the linear
# model's 8,510 and 120 fewer than the 128-unit network's 8,725.
