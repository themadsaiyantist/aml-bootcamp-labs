import torch
from torch import nn
import torch.nn.functional as F
from text import vocab, MAX_LEN, val_set
from attention import attention

torch.manual_seed(42)
embed = nn.Embedding(len(vocab), 32, padding_idx=0)
to_q, to_k, to_v = nn.Linear(32, 32), nn.Linear(32, 32), nn.Linear(32, 32)

def project(ids):
    with torch.no_grad():
        x = embed(ids)
        return to_q(x), to_k(x), to_v(x)

X = val_set.tensors[0][:64]
lengths = (X != 0).sum(dim=1)
print(X.shape, lengths.min().item(), lengths.max().item())
q, k, v = project(X)
pad = (X == 0).unsqueeze(1)
out, weights = attention(q, k, v, pad)
print((weights * pad).sum().item())
worst = 0.0
for n in range(64):
    alone = X[n:n + 1, :lengths[n]]
    o, _ = attention(*project(alone))
    worst = max(worst, (out[n, :lengths[n]] - o[0]).abs().max().item())
print(worst < 1e-6)
print(torch.allclose(out, F.scaled_dot_product_attention(q, k, v, attn_mask=~pad), atol=1e-6))
causal = torch.triu(torch.ones(MAX_LEN, MAX_LEN, dtype=torch.bool), diagonal=1)
both = pad | causal
out_c, weights_c = attention(q, k, v, both)
print(both.shape, torch.allclose(out_c[:, 0], v[:, 0], atol=1e-6))
print(torch.allclose(out_c, F.scaled_dot_product_attention(q, k, v, attn_mask=~both), atol=1e-6))
print(weights.numel() * weights.element_size(), 64 * 512 * 512 * 4)
