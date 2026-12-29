import torch
from torch import optim
from torch.optim.lr_scheduler import LambdaLR
from finetune import build, train_epoch, evaluate, val

STEPS, WARMUP = 3 * 251, 75

def warmup_decay(step):
    return min((step + 1) / WARMUP, (STEPS - step) / (STEPS - WARMUP))

model, head = build()
optimizer = optim.AdamW(list(model.parameters()) + list(head.parameters()), lr=3e-4)
scheduler = LambdaLR(optimizer, warmup_decay)
generator = torch.Generator().manual_seed(42)
print(f"{scheduler.get_last_lr()[0]:.2e}")
loss = train_epoch(model, head, optimizer, generator)
scheduler.step()
print(f"{loss:.4f}", f"{evaluate(model, head, val):.4f}", f"{scheduler.get_last_lr()[0]:.2e}", scheduler.last_epoch)
# One epoch at 4e-6 reads 0.0305 against the scheduled run's 0.8125:
# the warmup reaches the peak after 74 steps, 74 epochs at this pace.
# The fix is the one line inside train_epoch, scheduler.step() per batch.
