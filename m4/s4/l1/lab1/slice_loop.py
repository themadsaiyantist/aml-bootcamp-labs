from prep_net import X_fit, y_fit, X_val, y_val
from train_loop import loss_fn, validate

# the first 200 fit rows, memorized on purpose
X_slice, y_slice = X_fit[:200], y_fit[:200]

def fit(model, optimizer, X, y, epochs, report=()):
    train_losses, val_losses = [], []
    for epoch in range(1, epochs + 1):
        loss = loss_fn(model(X), y)
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()
        train_losses.append(loss.item())
        val_losses.append(validate(model, X_val, y_val))
        if epoch in report:
            print(epoch, f"{train_losses[-1]:.4f}", f"{val_losses[-1]:.4f}")
    return train_losses, val_losses
