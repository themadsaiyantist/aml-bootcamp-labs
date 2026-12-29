# Lab 1: Eigenvectors by Hand, Then Three Columns That Barely Move Together

From [Eigenvectors, and What PCA Is Doing](https://themadsaiyantist.com/curriculum/m3/s8/l2), Lesson 3.8.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `eigen_check.py` in this folder, multiply `M = np.array([[5, 2], [2, 2]])` by each of `[2, 1]`, `[1, -2]`, `[1, 1]` and `[-4, -2]` in one loop, printing each vector beside its product. Say in a comment which are eigenvectors of `M` and with which eigenvalue, and show that the two you found sit at a right angle.

Then, in `three_columns.py`:

- Standardize `year_built`, `distance_km` and `price` with the lesson's median fill and scaler on all 3,000 listings.
- Build their correlation matrix, check it against pandas' `corr` of the filled columns and print it rounded to three decimals.
- Run `np.linalg.eigh` on it, and print the eigenvalues largest first and their sum.
- Check all three pairs and the right angles.
- Print the largest eigenvalue's eigenvector with the column names.
- Print that eigenvalue's share of the total, and compare it in a comment with the six columns' 3.338 of 6.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
python step2.py
```
