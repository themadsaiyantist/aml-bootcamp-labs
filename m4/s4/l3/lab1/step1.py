import torch
from torch import nn, optim
from prep_net import X_fit, y_fit, X_val, y_val
from train_loop import network, validate
from stopping import early_stop

model = network()           # width 32, the default
state = model.state_dict()  # before the fit
for name, tensor in state.items():
    print(name, tuple(tensor.shape))
print(sum(t.numel() for t in state.values()))
optimizer = optim.SGD(model.parameters(), lr=0.1)
stopped, best_epoch, best_loss = early_stop(model, optimizer, X_fit, y_fit, 100, 2000)
print(stopped, best_epoch, f"{best_loss:.4f}")
print(state["0.weight"][0, :3])
torch.save(model.state_dict(), "price_mlp32.pt")
fresh = network()
print(fresh.load_state_dict(torch.load("price_mlp32.pt", weights_only=True)))
print(f"{validate(fresh, X_val, y_val):.4f}")
try:
    fresh.load_state_dict(torch.load("price_mlp.pt", weights_only=True))
except RuntimeError as err:
    for line in str(err).splitlines():
        print(line.strip())
class Wrapped(nn.Module):
    def __init__(self):
        super().__init__()
        self.layers = network()

    def forward(self, X):
        return self.layers(X)

wrapped = Wrapped()
print(list(wrapped.state_dict()))
try:
    wrapped.load_state_dict(torch.load("price_mlp32.pt", weights_only=True))
except RuntimeError as err:
    for line in str(err).splitlines():
        print(line.strip())
print(wrapped.layers.load_state_dict(torch.load("price_mlp32.pt", weights_only=True)))
print(f"{validate(wrapped, X_val, y_val):.4f}")
