# Lab 2: Parse a Scraped Column, Then Shrink a Table

From [Data Types and Conversion](https://themadsaiyantist.com/curriculum/m2/s5/l2), Lesson 2.5.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

A scraper delivered room counts as text: `raw_rooms = pd.Series(["3", "4", "two", "5", "", "6"])`. Run `pd.to_numeric` on it in its default mode inside a `try` and print the error's message. Then convert it with `errors="coerce"` and print the missing count before and after. Add a comment that names each value that was lost and says why only one of them raised.

Downcast the coerced column with `downcast="integer"` and print its dtype, then drop its gaps, downcast again and print the dtype.

Finally, load `housing.csv` and downcast `rooms` and `year_built`, with the result assigned back. Print the frame's deep memory before and after, the bytes saved, and the two new dtypes.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
python step2.py
```
