import torch
from torch import nn, optim
from sklearn.metrics import mean_absolute_error, r2_score
from prep_net import X_fit, y_fit, X_val, y_val

loss_fn = nn.MSELoss()

def network(width=32):
    torch.manual_seed(42)
    return nn.Sequential(nn.Linear(18, width), nn.ReLU(), nn.Linear(width, 1))

def validate(model, X, y):
    model.eval()
    with torch.no_grad():
        loss = loss_fn(model(X), y)
    model.train()
    return loss.item()

def run(model, optimizer, epochs, report=()):
    train_losses, val_losses = [], []
    for epoch in range(1, epochs + 1):
        loss = loss_fn(model(X_fit), y_fit)
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()
        train_losses.append(loss.item())
        val_losses.append(validate(model, X_val, y_val))
        if epoch in report:
            print(epoch, f"{train_losses[-1]:.4f}", f"{val_losses[-1]:.4f}")
    return train_losses, val_losses

def score(model, X, frame):
    model.eval()
    with torch.no_grad():
        pred = model(X).squeeze(1).numpy() * 100_000
    model.train()
    return mean_absolute_error(frame["price"], pred), r2_score(frame["price"], pred)

if __name__ == "__main__":
    model = network()
    optimizer = optim.SGD(model.parameters(), lr=0.1)
    run(model, optimizer, 500, (1, 10, 50, 100, 200, 500))
