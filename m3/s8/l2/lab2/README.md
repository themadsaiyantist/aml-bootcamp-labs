# Lab 2: Four Columns That Move Together

From [Eigenvectors, and What PCA Is Doing](https://themadsaiyantist.com/curriculum/m3/s8/l2), Lesson 3.8.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `four_columns.py`:

- Standardize `area_sqm`, `rooms`, `bathrooms` and `price` the same way.
- Fit `PCA()` on them and run `eigh` on their correlation matrix.
- Show that `components_` matches `eigh`'s eigenvectors once the signs are dropped, and print the first component from each.
- Print the variance shares.
- Check that the components are perpendicular and of length 1, and that every listing keeps its distance from the center.

Then keep one component:

- Print the share it keeps, the mean squared error of the table rebuilt from it and the share of each column it rebuilds.
- Score the listing at position 2 on that component by hand with a dot product and with `transform`.
- Print the listing beside its rebuild in listing units.
- Finally, fit one component on the filled but unscaled columns and print it and its share.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
