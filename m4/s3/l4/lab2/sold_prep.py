import torch
from prep_net import fit_rows, val_rows, test_rows, prep

# the fit rows' price statistics, applied to every set
price_mu, price_sd = fit_rows["price"].mean(), fit_rows["price"].std(ddof=0)

def features(frame):
    X, _ = prep(frame)
    z = (frame["price"] - price_mu) / price_sd
    price = torch.tensor(z.to_numpy(), dtype=torch.float32).unsqueeze(1)
    return torch.cat([X, price], dim=1)

def label(frame):
    sold = torch.tensor(frame["sold_in_30_days"].to_numpy(), dtype=torch.float32)
    return sold.unsqueeze(1)

X_fit, y_fit = features(fit_rows), label(fit_rows)
X_val, y_val = features(val_rows), label(val_rows)
X_test, y_test = features(test_rows), label(test_rows)

if __name__ == "__main__":
    print(X_fit.shape, X_val.shape, X_test.shape)
    print(X_fit[0])
    print(fit_rows["sold_in_30_days"].head(3).tolist(), fit_rows["sold_in_30_days"].dtype)
    print(y_fit[:3].squeeze(1), y_fit.dtype, y_fit.shape)
    print(round(y_fit.mean().item(), 3), round(y_val.mean().item(), 3), int(y_val.sum()))
