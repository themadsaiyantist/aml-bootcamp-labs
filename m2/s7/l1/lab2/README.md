# Lab 2: Year Built Against Price

From [Center, Spread, Shape and Correlation](https://themadsaiyantist.com/curriculum/m2/s7/l1), Lesson 2.7.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `year_price.py` in this folder, loading the table without its repeated rows. Print, in this order:

- Pearson's and Spearman's coefficients between `year_built` and `price`, to three decimal places
- the listings built before 1950, then both coefficients again without them
- how many rows the `year_built` and `price` coefficient rests on
- how many rows have a value in all four numeric columns, and Pearson's coefficient computed on those complete rows only
- the Pearson matrix minus the Spearman matrix for the numeric columns, rounded to three places

Name in a comment the pair on which the two methods disagree most. End with a comment stating what the `year_built` coefficient lets you claim and what it does not.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python year_price.py
```
