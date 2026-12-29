# Lab 2: Booster or Network on the Listings

From [The Architecture Map and the Boundary](https://themadsaiyantist.com/curriculum/m5/s4/l3), Lesson 5.4.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

A pricing team has Lesson 4.3.1's 18 columns and Lesson 4.4.3's network, `network(128)` early-stopped. The network misses a validation listing by 44,825 on average, with an R² of 0.859. Test the map's first row against it on the same fit and validation rows.

In `listing_choice.py`, import `fit_rows`, `val_rows`, `X_fit` and `X_val` from `prep_net`. Fit `HistGradientBoostingRegressor(random_state=42)` on the 18 columns against the price in currency, then the same with `max_depth=2` and `max_iter=500`, and print each one's validation MAE and R². Then give the booster three columns the network never read, each as a float with its gaps left as `nan`:

- `year_built`
- the year of `listing_date`
- `energy_rating` as a number from 0 for `A` to 6 for `G`

Print the gaps in `year_built` and `energy_rating` among the fit rows, then the third booster's MAE and R². Say which model the validation rows choose and what the choice cost.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
