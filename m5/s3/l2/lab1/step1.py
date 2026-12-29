import math
import torch
from torch import nn
from text import vocab, tokenize

tokens = tokenize("My card never arrived.")
ids = torch.tensor([[vocab[t] for t in tokens]])
torch.manual_seed(42)
embed = nn.Embedding(len(vocab), 8, padding_idx=0)
to_q, to_k, to_v = nn.Linear(8, 8), nn.Linear(8, 8), nn.Linear(8, 8)
with torch.no_grad():
    x = embed(ids)
    q, k, v = to_q(x), to_k(x), to_v(x)
i = tokens.index("card")
row = [math.exp((q[0, i] * k[0, j]).sum().item() / math.sqrt(8)) for j in range(len(tokens))]
total = sum(row)
row = [r / total for r in row]
mixed = sum(row[j] * v[0, j] for j in range(len(tokens)))
print(tokens, i)
print([round(r, 4) for r in row], round(sum(row), 4))
weights = (q @ k.transpose(-2, -1) / math.sqrt(8)).softmax(dim=-1)
out = weights @ v
print(torch.allclose(weights[0, i], torch.tensor(row)), torch.allclose(out[0, i], mixed, atol=1e-6))
print(tokens[weights[0, i].argmax()])
for d in (8, 512):
    torch.manual_seed(42)
    embed = nn.Embedding(len(vocab), d, padding_idx=0)
    to_q, to_k = nn.Linear(d, d), nn.Linear(d, d)
    with torch.no_grad():
        q, k = to_q(embed(ids)), to_k(embed(ids))
    raw = q @ k.transpose(-2, -1)
    for name, scores in (("raw", raw), ("scaled", raw / math.sqrt(d))):
        print(d, name, f"{scores.softmax(dim=-1)[0, i].max().item():.4f}")
