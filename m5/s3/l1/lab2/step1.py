import torch
from torch import nn, optim
from text import vocab, intents, order, train_loader, val_loader, val_set
from image_loop import train_epoch, accuracy

class LearnedPad(nn.Module):
    def __init__(self, dim):
        super().__init__()
        self.embed = nn.Embedding(len(vocab), dim)
        self.head = nn.Linear(dim, len(intents))

    def forward(self, ids):
        real = (ids != 0).sum(dim=1, keepdim=True)
        return self.head(self.embed(ids).sum(dim=1) / real)

order.manual_seed(42)
torch.manual_seed(42)
model = LearnedPad(64)
start = model.embed.weight[0].detach().clone()
optimizer = optim.Adam(model.parameters(), lr=0.01)
for epoch in range(10):
    train_epoch(model, optimizer, train_loader)
print(f"{accuracy(model, val_loader):.4f}", round(start.norm().item(), 4), round(model.embed.weight[0].norm().item(), 4))
X, Y = val_set.tensors
lengths = (X != 0).sum(dim=1)
model.eval()
with torch.no_grad():
    alone = torch.cat([model(x[:n].unsqueeze(0)).argmax(dim=1) for x, n in zip(X, lengths)])
    padded = model(X).argmax(dim=1)
print(f"{(alone == Y).float().mean().item():.4f}", (alone != padded).sum().item())
# The sum still runs over all 48 positions, and without padding_idx
# every pad adds the pad row, so a padded query's sum carries 48 minus
# its length copies of it, and the same query served alone carries none.
