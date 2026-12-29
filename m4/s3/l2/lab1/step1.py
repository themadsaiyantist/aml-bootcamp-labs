import torch
from torch import nn
from sklearn.metrics import roc_auc_score
from sold_prep import X_val, y_val

torch.manual_seed(42)
neuron = nn.Linear(19, 1)
print(neuron.weight.shape, neuron.bias.shape)
w = neuron.weight[0]
print(f"{w[0].item():.4f} {w[1].item():.4f} {w[2].item():.4f} {neuron.bias.item():.4f}")
with torch.no_grad():
    logits = neuron(X_val)
z = logits[:4].squeeze(1)
print(z)
print(torch.sigmoid(z))
print(torch.allclose(torch.sigmoid(z), 1 / (1 + torch.exp(-z))))
p = torch.sigmoid(logits)
print(round(p.min().item(), 3), round(p.max().item(), 3), int((logits >= 0).sum()))

loss_fn = nn.BCEWithLogitsLoss()
start = loss_fn(logits, y_val)
hand = -(y_val * torch.log(p) + (1 - y_val) * torch.log(1 - p)).mean()
print(f"{start.item():.4f} {hand.item():.4f}")
print(f"{loss_fn(p, y_val).item():.4f}")
print(round(roc_auc_score(y_val.squeeze(1).numpy(), p.squeeze(1).numpy()), 3))
try:
    loss_fn(logits, y_val.long())
except RuntimeError as err:
    print(err)
try:
    loss_fn(logits, y_val.squeeze(1))
except ValueError as err:
    print(err)
# One weight per column, one bias and a sigmoid on the score is Lesson 3.4.1's
# logistic regression, and this loss is its log loss: the fit is what differs.
