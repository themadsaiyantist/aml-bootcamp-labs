# Lab 2: The Forest Online, and a Launch in Two Neighborhoods

From [Offline Gains and Online Reality](https://themadsaiyantist.com/curriculum/m3/s7/l2), Lesson 3.7.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `forest_online.py`, importing from `price_models.py`, in this order:

- Fit the linear pipeline and the forest once, and keep each one's absolute miss on every test listing. Print the forest's offline gain, the linear pipeline's MAE minus the forest's.
- With one generator, `np.random.default_rng(42)`, split the 600 test listings at random into two halves of 300, one per model, 2,000 times. Print the share of tests in which the forest looks worse.
- With the same generator, simulate 2,000 tests each of 2,400, 9,600 and 38,400 listings drawn with replacement, half per model. Print each size beside its share.
- Print both models' MAE in each neighborhood beside the number of test listings there. Then print the neighborhoods where the forest's MAE is above the linear pipeline's.
- Print each model's MAE in a launch market of Downtown and Riverside listings, half each, and the forest's gain in that market.
- Print that gain's paired 95 percent interval from 2,000 resamples of each neighborhood's test listings, drawn Downtown first with a fresh `np.random.default_rng(42)`.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python forest_online.py
```
