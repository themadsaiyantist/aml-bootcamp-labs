import matplotlib.pyplot as plt
from sklearn.metrics import mean_absolute_error
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from price_models import X_fit, X_val, y_fit, y_val, fill_scale, make_prep

sizes = [500, 600, 800, 1000, 1200, 1500, 1800]


def curve_of(model, X, y):
    on_slice, on_val = [], []
    for n in sizes:
        X_n, y_n = X.iloc[:n], y.iloc[:n]
        model.fit(X_n, y_n)
        on_slice.append(round(mean_absolute_error(y_n, model.predict(X_n))))
        on_val.append(round(mean_absolute_error(y_val, model.predict(X_val))))
    return on_slice, on_val


def knn(k):
    neighbors = KNeighborsRegressor(n_neighbors=k)
    return make_pipeline(make_prep(fill_scale()), neighbors)


fig, axes = plt.subplots(
    1, 3, figsize=(15, 4), sharey=True, layout="constrained"
)
for ax, k in zip(axes, [1, 10, 100]):
    on_slice, on_val = curve_of(knn(k), X_fit, y_fit)
    ax.plot(sizes, on_slice, marker="o", label="rows fitted on")
    ax.plot(sizes, on_val, marker="o", label="validation rows")
    ax.set_title(f"k={k}")
    ax.set_xlabel("fit rows used")
    ax.legend()
axes[0].set_ylabel("MAE")
fig.savefig("knn_curves.png", dpi=150, bbox_inches="tight")
for ax in axes:
    print(ax.get_title())
    for line in ax.lines:
        print(line.get_ydata())
plt.close(fig)
print(curve_of(knn(100), X_fit.iloc[::-1], y_fit.iloc[::-1])[1])
# k=1: the slice line is 0 and the gap is the whole validation miss,
# 88,975 at 1,800 rows. The validation line fell by 7,130, so rows
# help it a little, and less capacity helps more.
# k=10: a gap of 3,031 at 1,800 rows, and both lines still falling.
# k=100: the lines met at every slice, within 2,070, and both kept
# falling, the validation line by 14,177 here and 16,909 from the
# other end. Met is not flat: more rows still lower this model's miss.
