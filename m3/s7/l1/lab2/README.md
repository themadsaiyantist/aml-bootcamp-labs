# Lab 2: Forest Against Boosting, and Batches of Every Size

From [Sampling, Confidence Intervals and Hypothesis Testing](https://themadsaiyantist.com/curriculum/m3/s7/l1), Lesson 3.7.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `forest_or_boosting.py`, importing `errors`, compare the forest with boosting on the same 600 test listings. Take each difference as the forest's error minus boosting's. Print, in this order:

- the mean difference and how many listings boosting priced closer
- the paired 95 percent interval and each model's own interval, from 2,000 resamples drawn with `np.random.default_rng(42)`
- the sign-flip p, from 10,000 rows of signs drawn with a fresh `np.random.default_rng(42)`
- `ttest_rel`'s p

Then center the differences. With one more fresh `np.random.default_rng(42)`, run 1,000 batches each of 1, 5, 20 and 50 tests. For each size, print the share of batches holding at least one p below 0.05 beside `1 - 0.95 ** m`. End with a comment on what a report may say about the two models.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
