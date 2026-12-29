# Lab 2: Filtering and Ordering the Listings

From [SQLite - Your First Query, Filtering and Ordering](https://themadsaiyantist.com/curriculum/m2/s1/l1), Lesson 2.1.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work on `listings` as `build_housing_db.py` leaves it, sending every value through a `?` placeholder. In this order:

- Print the Riverside and Eastgate listings under 400000.
- Count the listings whose condition is `'good'` and those whose condition is not. Print both counts beside 12, then print the id both queries missed.
- Print the three cheapest listings that have a price, then the next three, with page size and offset as parameters.
- Print every listing's id and price per square meter to one decimal, lowest first, the listing with no price last.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
