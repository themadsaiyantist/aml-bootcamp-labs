# Lab 2: Drop the Rows Without a Target, Fill the Rest

From [Missing Data](https://themadsaiyantist.com/curriculum/m2/s5/l1), Lesson 2.5.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Load `housing.csv` and print how many rows each of three drops keeps, and how many it costs: `dropna()`, `dropna(subset=["price"])` and `dropna(subset=["price", "listing_date"])`.

Then build a frame a price model could train on, in this order:

- Drop the listings without a price, printing the row count before and after.
- On what remains, add the indicator columns `area_was_missing` and `condition_was_missing`.
- Fill `area_sqm` with its median and `condition` with the label "unknown" in one `fillna` call.
- Print the gaps left in every column and how many rows each indicator marks.

Finally, a lender publishes its mortgage rate once a month. Build `rate = pd.Series([6.9, None, 7.1, None], index=["2024-01", "2024-02", "2024-03", "2024-04"])`, fill it forward and print the result.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
python step2.py
python step3.py
```
