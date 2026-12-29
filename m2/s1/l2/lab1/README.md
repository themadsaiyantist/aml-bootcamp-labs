# Lab 1: Parks and Noise for Every Listing

From [Joins](https://themadsaiyantist.com/curriculum/m2/s1/l2), Lesson 2.1.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Run `build_housing_db.py` first. In a script that can run again, build a `STRICT` table `amenities` with `neighborhood` as its primary key and two required columns, `parks` (a whole number) and `noise_db` (a decimal). Insert these rows:

```python
AMENITIES = [
    ("Downtown", 2, 68.5),
    ("Riverside", 4, 52.0),
    ("Hillcrest", 3, 47.5),
    ("Eastgate", 1, 61.0),
    ("Northend", 5, 44.0),
]
```

Then, in this order:

- Insert a second Downtown row, `("Downtown", 3, 66.0)`, and catch and print the error.
- Inner join `listings` to `amenities` and print each listing's id, neighborhood, price, parks and noise level in id order.
- Print the number of listings beside the number of joined rows.
- Print the neighborhoods the join dropped, found with a Python set difference from Lesson 1.4.3.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
