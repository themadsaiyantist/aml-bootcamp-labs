import pandas as pd
import torch

listings = pd.read_csv("listings.csv")
has_area = listings.dropna(subset=["area_sqm"])
X = torch.tensor(has_area[["area_sqm", "rooms"]].to_numpy(), dtype=torch.float32)
print(X.shape, X.dtype)  # torch.Size([2875, 2]) torch.float32

mu = X.mean(dim=0)
print(mu)                # tensor([99.0200,  3.5621])
print(X.std(dim=0))      # tensor([44.0666,  1.7028])
sigma = X.std(dim=0, correction=0)
print(sigma)             # tensor([44.0589,  1.7025])
# correction=0 divides by the count, 2,875, the rule StandardScaler followed in 3.2.1,
# where PyTorch's default correction=1 divides by 2,874

Z = (X - mu) / sigma     # (2875, 2) against (2,), twice
print(Z.shape)           # torch.Size([2875, 2])
print(Z[:2])
centered = torch.allclose(Z.mean(dim=0), torch.zeros(2), atol=1e-4)
print(centered)
print(Z.std(dim=0, correction=0))
print((Z.abs() > 3).sum(dim=0))

try:
    X - X.mean(dim=1)
except RuntimeError as err:
    print(err)
# keepdim=True keeps a (2875, 1) shape, which broadcasts across the two columns
wrong_mu = X.mean(dim=1, keepdim=True)
wrong_sigma = X.std(dim=1, keepdim=True, correction=0)
wrong = (X - wrong_mu) / wrong_sigma
print(wrong.shape)
print(wrong[:2])

# every row is 1 and -1: each listing standardized against its own two
# numbers, and its area is always the larger of the two
mu64 = X.double().mean(dim=0)
Z64 = (X - mu64) / sigma
print(Z64.dtype)                       # torch.float64
print(torch.allclose(Z64.float(), Z))  # True
