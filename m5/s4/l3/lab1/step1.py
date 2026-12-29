import torch
from torch import nn, optim

gen = torch.Generator().manual_seed(42)
faults = torch.tensor([[0.0, 1.0, 2.0, 1.0, 0.0], [0.0, 2.0, 0.0, -2.0, 0.0], [0.0, -1.0, -2.0, -1.0, 0.0]])

def windows(n, low, high):
    x = 0.3 * torch.randn(n, 1, 64, generator=gen)
    y = torch.randint(0, 3, (n,), generator=gen)
    starts = torch.randint(low, high, (n,), generator=gen)
    for i in range(n):
        x[i, 0, starts[i]:starts[i] + 5] += faults[y[i]]
    return x, y

X_fit, y_fit = windows(3000, 0, 28)
X_in, y_in = windows(1000, 0, 28)
X_out, y_out = windows(1000, 32, 60)
print(X_fit.shape, y_fit.bincount().tolist())

def run(name, model):
    optimizer = optim.Adam(model.parameters(), lr=0.01)
    for epoch in range(30):
        loss = nn.functional.cross_entropy(model(X_fit), y_fit)
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()
    model.eval()
    with torch.no_grad():
        seen = (model(X_in).argmax(dim=1) == y_in).float().mean().item()
        moved = (model(X_out).argmax(dim=1) == y_out).float().mean().item()
    print(name, f"{seen:.4f}", f"{moved:.4f}", sum(p.numel() for p in model.parameters()))

torch.manual_seed(42)
run("linear", nn.Sequential(nn.Flatten(), nn.Linear(64, 3)))
torch.manual_seed(42)
run("conv flatten", nn.Sequential(nn.Conv1d(1, 8, 5), nn.ReLU(), nn.Flatten(), nn.Linear(8 * 60, 3)))
torch.manual_seed(42)
run("conv max", nn.Sequential(nn.Conv1d(1, 8, 5), nn.ReLU(), nn.AdaptiveMaxPool1d(1), nn.Flatten(), nn.Linear(8, 3)))
torch.manual_seed(42)
run("conv mean", nn.Sequential(nn.Conv1d(1, 8, 5), nn.ReLU(), nn.AdaptiveAvgPool1d(1), nn.Flatten(), nn.Linear(8, 3)))
