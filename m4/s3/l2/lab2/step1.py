import numpy as np
import torch
from torch import nn, optim
from sklearn.metrics import accuracy_score, confusion_matrix, roc_auc_score
from sold_prep import X_fit, y_fit, X_val, y_val

sold_val = y_val.squeeze(1).numpy()
bce = nn.BCEWithLogitsLoss()

def train_one(epochs, report):
    torch.manual_seed(42)
    neuron = nn.Linear(19, 1)
    optimizer = optim.SGD(neuron.parameters(), lr=0.1)
    for epoch in range(1, epochs + 1):
        loss = bce(neuron(X_fit), y_fit)
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()
        neuron.eval()
        with torch.no_grad():
            out = neuron(X_val)
            val_loss = bce(out, y_val).item()
            proba = torch.sigmoid(out).squeeze(1).numpy()
        neuron.train()
        if epoch in report:
            auc = roc_auc_score(sold_val, proba)
            print(epoch, f"{loss.item():.4f}", f"{val_loss:.4f}", round(auc, 3))
    return proba

proba = train_one(300, (1, 100, 300))
print(round(proba.min(), 3), round(proba.max(), 3), round(proba.mean(), 3))
for threshold in (0.5, 0.3, 0.2):
    called = proba >= threshold
    found = int((called & (sold_val == 1)).sum())
    accuracy = round(accuracy_score(sold_val, called), 3)
    print(threshold, int(called.sum()), found, accuracy, confusion_matrix(sold_val, called).ravel())
ce = nn.CrossEntropyLoss()
classes_fit, classes_val = y_fit.squeeze(1).long(), y_val.squeeze(1).long()
torch.manual_seed(42)
pair = nn.Linear(19, 2)
optimizer = optim.SGD(pair.parameters(), lr=0.1)
for epoch in range(1, 301):
    loss = ce(pair(X_fit), classes_fit)
    loss.backward()
    optimizer.step()
    optimizer.zero_grad()
    pair.eval()
    with torch.no_grad():
        out = pair(X_val)
        val_loss = ce(out, classes_val).item()
        proba_two = torch.softmax(out, dim=1)[:, 1].numpy()
        pred = out.argmax(dim=1).numpy()
    pair.train()
    if epoch in (1, 100, 300):
        auc = roc_auc_score(sold_val, proba_two)
        print(epoch, f"{loss.item():.4f}", f"{val_loss:.4f}", round(auc, 3), int(pred.sum()))
print(np.array_equal(pred, proba_two >= 0.5))
print(confusion_matrix(sold_val, pred).ravel())

long_run = train_one(3000, (1000, 3000))
# 0.662 at 3,000 epochs and still rising, against LogisticRegression's 0.665
