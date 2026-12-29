# Lab 1: Profile a Listing Export, and Find the Column That Is Not Numbers

From [Installing NumPy, the ndarray and Generating Arrays](https://themadsaiyantist.com/curriculum/m2/s2/l1), Lesson 2.2.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Five listings arrive as Python lists, exported from a spreadsheet:

```python
prices = [310000, 455000, 289000, 520000, 398000]
area_sqm = [72.5, 110.0, 64.0, 135.5, 98.0]
rooms = [3, 4, 2, 5, 4]
year_built = [1998, 2005, "n/a", 2016, 1987]
```

In a script `listing_profile.py`, print `np.__version__` first. Then turn each list into an array. For each array, print its name, `dtype`, `shape` and `size` on one line. Print the `year_built` array itself. Add a comment naming the array that is not numeric and the two signs of it in what you printed.

Convert that array to integers with `astype` inside a `try`, and print the error. The sheet's owner then sends the export again with every year written as text, the missing one filled in as `"1991"`. Convert that version to integers and print it.

Finally, build a feature table with one row per listing and three columns, `area_sqm`, `rooms` and `age`, using the ages `[28, 21, 35, 10, 39]`. Use `zip` to turn the three lists into rows. Print the table, then its `shape`, `ndim`, `size`, `len` and `dtype`, and say in a comment why the room counts no longer print as whole numbers.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
python step2.py
```
