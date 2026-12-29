import pandas as pd
import torch

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(device)                               # cpu

listings = pd.read_csv("listings.csv")
has_area = listings.dropna(subset=["area_sqm"])
X = torch.tensor(has_area[["area_sqm", "rooms"]].to_numpy(), dtype=torch.float32)
price = torch.tensor(has_area["price"].to_numpy(), dtype=torch.float32)
X = X.to(device)
price = price.to(device)
print(X.to(device) is X)                    # True

w = torch.tensor([[3000.0], [10000.0]], device=device)
b = 50000.0
pred = X @ w + b
print(pred.shape)                           # torch.Size([2875, 1])
print(pred[:3, 0])                          # tensor([637100., 151500., 530800.])
print((pred - price).shape)                 # torch.Size([2875, 2875])
# (2875, 1) against (2875,) pairs every prediction with every price
resid = pred.squeeze(1) - price
print(resid.shape)                          # torch.Size([2875])
print(f"{(resid ** 2).mean().item():.4e}")  # 1.7331e+10
try:
    X @ w.double()
except RuntimeError as err:
    print(err)
flat = w.view(-1)    # a (2,) view of the (2, 1) column
flat[0] = 3500.0
print(w.squeeze(1))  # tensor([ 3500., 10000.])
w.sub_(500.0)        # in place, so flat sees it too
print(flat)          # tensor([3000., 9500.])
print(X.is_contiguous())
try:
    X.view(-1)
except RuntimeError as err:
    print(err)
print(X.reshape(-1)[:4])
try:
    pred.cuda()
except AssertionError as err:
    print(err)
print(pred.cpu().numpy()[:3, 0])
