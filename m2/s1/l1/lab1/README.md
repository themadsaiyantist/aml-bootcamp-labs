# Lab 1: A Valuations Table

From [SQLite - Your First Query, Filtering and Ordering](https://themadsaiyantist.com/curriculum/m2/s1/l1), Lesson 2.1.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Several models estimate each listing's price. In `housing.db`, build a `STRICT` table `valuations`, in a script that can run any number of times. The table has an `INTEGER PRIMARY KEY` named `id` and four required columns:

- `listing_id`, a whole number
- `model`, text
- `estimate`, a whole number
- `valued_on`, text

Insert these rows with one `executemany` call and commit them.

```python
VALUATIONS = [
    (1, 1, "baseline", 455500, "2024-03-05"),
    (2, 1, "gbm", 468250, "2024-03-05"),
    (3, 7, "baseline", 431000, "2024-03-20"),
    (4, 7, "gbm", 418900, "2024-03-20"),
]
```

Then, in the same script and in this order:

- Insert an estimate that arrived as the text `'415k'`, catching and printing the error.
- Inside `with con:`, insert listing 10's `gbm` estimate of 391200 on `2024-03-26` with `None` as its id. Then print the ids a second connection sees.
- Print each valuation's id, model and estimate in thousands. Show the estimate twice: as `estimate / 1000`, and rounded to one decimal as `estimate_k`.
- Print the distinct model names.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
