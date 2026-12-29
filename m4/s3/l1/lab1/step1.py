import torch
from torch import nn, optim
from prep_net import val_rows, numeric, text, X_fit, y_fit, X_val, y_val
from train_loop import loss_fn, network

print(val_rows[numeric + text + ["price"]].iloc[0].to_dict())
print(X_val[0])
print(torch.allclose(X_fit[:, :4].mean(dim=0), torch.zeros(4), atol=1e-5))
print(X_fit[:, :4].std(correction=0, dim=0))
print(X_val[:, :4].mean(dim=0))
print(X_val[:, :4].std(correction=0, dim=0))
print(X_val[:, 4:11].sum(dim=1).unique(), X_val[:, 11:14].sum(dim=1).unique(), X_val[:, 14:].sum(dim=1).unique())
print(y_val.shape, y_val[:3].squeeze(1), round(y_val.mean().item(), 3))
print(f"{val_rows['price'].mean():,.0f}")
torch.manual_seed(42)
stack = nn.Sequential(nn.Linear(18, 8), nn.Linear(8, 1))
W1, b1 = stack[0].weight, stack[0].bias
W2, b2 = stack[1].weight, stack[1].bias
merged = nn.Linear(18, 1)
with torch.no_grad():
    merged.weight.copy_(W2 @ W1)
    merged.bias.copy_(W2 @ b1 + b2)
print(torch.allclose(stack(X_val), merged(X_val), atol=1e-5))
print(sum(p.numel() for p in stack.parameters()), sum(p.numel() for p in merged.parameters()))

bent = network(8)
print(torch.equal(bent[0].weight, stack[0].weight), torch.equal(bent[2].weight, stack[1].weight))
print(torch.allclose(bent(X_val), merged(X_val), atol=1e-5))
with torch.no_grad():
    hidden = bent[0](X_val[:4])
    print(hidden.shape, (hidden < 0).sum().item(), (bent[1](hidden) == 0).sum().item())
    print(bent(X_val[:4]).squeeze(1))
    print(merged(X_val[:4]).squeeze(1))
y_fit_raw = y_fit * 100_000
for target in (y_fit_raw, y_fit):
    bent = network(8)
    optimizer = optim.SGD(bent.parameters(), lr=0.1)
    for epoch in range(1, 6):
        loss = loss_fn(bent(X_fit), target)
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()
        print(epoch, f"{loss.item():.4f}")
