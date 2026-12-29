import pandas as pd
import torch

listings = pd.read_csv("listings.csv")
has_area = listings.dropna(subset=["area_sqm"])
rooms = torch.tensor(has_area["rooms"].to_numpy(), dtype=torch.float32)
price = torch.tensor(has_area["price"].to_numpy(), dtype=torch.float32)
X = torch.tensor(has_area[["rooms", "bathrooms"]].to_numpy(), dtype=torch.float32)

print(rooms.shape, rooms.ndim)      # torch.Size([2875]) 1
print(X.shape, X.ndim)              # torch.Size([2875, 2]) 2
print(X.numel(), len(X))            # 5750 2875

mean_rooms = rooms.mean()
print(mean_rooms)                   # tensor(3.5621)
print(mean_rooms.shape)             # torch.Size([])
print(mean_rooms.item())            # 3.562087059020996
print(round(mean_rooms.item(), 2))  # 3.56
print(round(rooms.sum().item()))    # 10241
many = rooms >= 5
print(many.dtype)                        # torch.bool
print(many.sum())                        # tensor(766)
print(round(price[many].mean().item()))  # 559466

as_counts = rooms.long()
print(as_counts.dtype)                   # torch.int64
print(as_counts.sum())                   # tensor(10241)

torch.manual_seed(42)
order = torch.randperm(len(rooms))
print(order[:5])                         # tensor([ 292, 2688, 1152, 2249, 1480])
print(order.dtype)                       # torch.int64
w = torch.randn(2)
print(w)                                 # tensor([0.3918, 0.9243])
torch.manual_seed(42)
print(torch.randperm(len(rooms))[:5])    # tensor([ 292, 2688, 1152, 2249, 1480])
