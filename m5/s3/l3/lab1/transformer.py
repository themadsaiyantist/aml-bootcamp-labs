import torch
from torch import nn
from attention import attention
from text import MAX_LEN

class MultiHead(nn.Module):
    def __init__(self, d_model, heads):
        super().__init__()
        self.heads = heads
        self.q = nn.Linear(d_model, d_model)
        self.k = nn.Linear(d_model, d_model)
        self.v = nn.Linear(d_model, d_model)
        self.out = nn.Linear(d_model, d_model)

    def split(self, h):
        b, s, d = h.shape
        return h.view(b, s, self.heads, d // self.heads).transpose(1, 2)

    def forward(self, h, mask=None):
        b, s, d = h.shape
        q, k, v = self.split(self.q(h)), self.split(self.k(h)), self.split(self.v(h))
        out, weights = attention(q, k, v, mask)
        return self.out(out.transpose(1, 2).reshape(b, s, d))

class Block(nn.Module):
    def __init__(self, d_model, heads, d_ff):
        super().__init__()
        self.norm1 = nn.LayerNorm(d_model)
        self.attn = MultiHead(d_model, heads)
        self.norm2 = nn.LayerNorm(d_model)
        self.ffn = nn.Sequential(nn.Linear(d_model, d_ff), nn.ReLU(), nn.Linear(d_ff, d_model))

    def forward(self, h, mask=None):
        h = h + self.attn(self.norm1(h), mask)
        return h + self.ffn(self.norm2(h))

def pool(h, pad):
    keep = (~pad).unsqueeze(-1).float()
    return (h * keep).sum(dim=1) / keep.sum(dim=1)

class Encoder(nn.Module):
    def __init__(self, vocab_size, classes, d_model=64, heads=4, d_ff=128, depth=2, positions=True):
        super().__init__()
        self.tokens = nn.Embedding(vocab_size, d_model, padding_idx=0)
        self.positions = nn.Embedding(MAX_LEN, d_model) if positions else None
        self.blocks = nn.ModuleList([Block(d_model, heads, d_ff) for _ in range(depth)])
        self.norm = nn.LayerNorm(d_model)
        self.head = nn.Linear(d_model, classes)

    def forward(self, ids):
        pad = ids == 0
        h = self.tokens(ids)
        if self.positions is not None:
            h = h + self.positions(torch.arange(ids.shape[1]))
        for block in self.blocks:
            h = block(h, pad[:, None, None, :])
        return self.head(pool(self.norm(h), pad))

class Bag(nn.Module):
    def __init__(self, vocab_size, classes, d_model=64):
        super().__init__()
        self.tokens = nn.Embedding(vocab_size, d_model, padding_idx=0)
        self.head = nn.Linear(d_model, classes)

    def forward(self, ids):
        return self.head(pool(self.tokens(ids), ids == 0))
