import numpy as np


class Memorizer:
    def fit(self, X, y):
        self.prices_ = {}
        for row, price in zip(X.to_numpy(), y.to_numpy()):
            # a NumPy row cannot be a dictionary key, a tuple can
            self.prices_[tuple(row)] = price
        self.mean_ = y.mean()
        return self

    def predict(self, X):
        # a key it stored returns the price stored under it,
        # any other row returns the training mean
        return np.array([
            self.prices_.get(tuple(row), self.mean_)
            for row in X.to_numpy()
        ])
