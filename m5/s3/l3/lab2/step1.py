import math
import torch
from torch import nn
from text import vocab, intents, order, train_loader, val_loader
from image_loop import loss_fn, accuracy, train_epoch
from transformer import Block, Encoder

class Plain(Block):
    def forward(self, h, mask=None):
        h = self.attn(self.norm1(h), mask)
        return self.ffn(self.norm2(h))

def build(depth, shortcut):
    torch.manual_seed(42)
    order.manual_seed(42)
    model = Encoder(len(vocab), len(intents), depth=depth)
    if not shortcut:
        model.blocks = nn.ModuleList([Plain(64, 4, 128) for _ in range(depth)])
    return model

def spreads(model, ids):
    pad = ids == 0
    keep = ~pad[0]
    out = []
    with torch.no_grad():
        h = model.tokens(ids) + model.positions(torch.arange(ids.shape[1]))
        for block in model.blocks:
            h = block(h, pad[:, None, None, :])
            real = h[0][keep]
            gap = (real - real.mean(dim=0)).norm(dim=-1).mean()
            out.append(round((gap / real.norm(dim=-1).mean()).item(), 4))
    return out

ids, labels = next(iter(train_loader))
for shortcut in (True, False):
    model = build(6, shortcut)
    print(shortcut, spreads(model, ids))
    loss_fn(model(ids), labels).backward()
    print(f"{model.blocks[0].attn.q.weight.grad.norm().item():.2e}", f"{model.blocks[-1].attn.q.weight.grad.norm().item():.2e}")
for depth in (2, 6):
    for shortcut in (True, False):
        model = build(depth, shortcut)
        optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
        for epoch in range(3):
            loss = train_epoch(model, optimizer, train_loader)
        acc = accuracy(model, val_loader)
        model.eval()
        with torch.no_grad():
            calls = torch.cat([model(x).argmax(dim=1) for x, y in val_loader]).unique()
        print(depth, shortcut, f"{loss:.4f}", f"{acc:.4f}", len(calls))
print(round(math.log(len(intents)), 4), intents[calls[0]])
# At depth 2 the shortcut is worth 7.45 points after three epochs, and
# the plain stack still learns. At depth 6 the plain stack learns
# nothing: its loss sits at ln 77 and it calls one intent for every
# query, while the same six blocks with shortcuts score best of the four.
