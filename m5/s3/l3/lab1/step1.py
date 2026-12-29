import torch
from torch import nn
from text import vocab, encode
from transformer import MultiHead

class Unsplit(MultiHead):
    def split(self, h):
        b, s, d = h.shape
        return h.view(b, self.heads, s, d // self.heads)

torch.manual_seed(42)
embed = nn.Embedding(len(vocab), 64, padding_idx=0)
right = MultiHead(64, 4)
wrong = Unsplit(64, 4)
wrong.load_state_dict(right.state_dict())
reference = nn.MultiheadAttention(64, 4, batch_first=True)
with torch.no_grad():
    reference.in_proj_weight.copy_(torch.cat([right.q.weight, right.k.weight, right.v.weight]))
    reference.in_proj_bias.copy_(torch.cat([right.q.bias, right.k.bias, right.v.bias]))
    reference.out_proj.weight.copy_(right.out.weight)
    reference.out_proj.bias.copy_(right.out.bias)
pair = torch.tensor([encode("why was my card payment declined"), encode("why was my card payment approved")])
pad = pair == 0
with torch.no_grad():
    h = embed(pair)
    expected, _ = reference(h, h, h, key_padding_mask=pad)
    for name, layer in (("right", right), ("wrong", wrong)):
        out = layer(h, pad[:, None, None, :])
        moved = [round((out[0, t] - out[1, t]).abs().max().item(), 4) for t in range(6)]
        print(name, out.shape, torch.allclose(out, expected, atol=1e-5), moved)
base = torch.tensor([encode("why was my card payment declined")])
base_mask = (base == 0)[:, None, None, :]
with torch.no_grad():
    before = wrong(embed(base), base_mask)
    for position in range(6):
        other = base.clone()
        other[0, position] = vocab["transfer"]
        after = wrong(embed(other), base_mask)
        print(position, round((before[0, :6] - after[0, :6]).abs().max().item(), 4))
# view(b, heads, s, 16) regroups the numbers in memory order: head 0's
# rows 0 to 5 hold words 0 and 1, the other heads' rows 0 to 5 hold
# pads, and the mask keeps rows 0 to 5 as keys. Every real token reads
# words 0 and 1 alone. Every shape was right, so nothing was raised.
