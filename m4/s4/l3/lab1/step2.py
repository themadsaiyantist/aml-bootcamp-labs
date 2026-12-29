import torch
from prep_net import val_rows, X_val
from train_loop import network, score

model = network()
print(model.load_state_dict(torch.load("price_mlp32.pt", weights_only=True)))
model.eval()
print(model.state_dict()["0.weight"][0, :3])
mae, r2 = score(model, X_val, val_rows)
print(f"{mae:,.0f}", round(r2, 3))
