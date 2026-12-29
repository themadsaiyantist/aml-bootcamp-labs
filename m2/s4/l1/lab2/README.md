# Lab 2: Build a Table, Then Look at a Real One

From [Installing pandas, the Series and the DataFrame](https://themadsaiyantist.com/curriculum/m2/s4/l1), Lesson 2.4.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `table_lab.py`, build `sample` from a dict of lists holding five listings with the columns `price`, `area_sqm`, `rooms` and `condition`, values of your choice. Print its shape, its column names and its dtypes. Print the type and the shape of `sample["rooms"]` and of `sample[["rooms"]]`.

Then load `housing.csv` and run the first look in its order. End with the categories of `condition`, missing ones included, and the number of distinct values in `year_built`. Under each print, record in a comment what it showed:

- the size
- which columns have gaps, and how many
- the largest area and room count, and why neither is believable
- how many listings are in poor condition
- how many construction years the file holds

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
