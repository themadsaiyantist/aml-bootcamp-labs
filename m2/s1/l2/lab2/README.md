# Lab 2: Schools, Counted Before They Are Trusted

From [Joins](https://themadsaiyantist.com/curriculum/m2/s1/l2), Lesson 2.1.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Run `build_housing_db.py` first. A teammate built `schools` with no key, from these rows:

```python
SCHOOLS = [
    ("Downtown", "Central High", 8.1),
    ("Downtown", "Harbor Academy", 7.4),
    ("Riverside", "River Prep", 6.9),
    ("Hillcrest", "Hill School", 9.0),
    ("Hillcrest", "Crest Academy", 8.6),
    ("Eastgate", "East Primary", 5.8),
    ("Lakeview", "Lake School", 7.7),
]
```

Build the table and left join `listings` to it. Print:

- the row count before and after
- the neighborhoods `schools` holds more than once
- the listings that found no school

Then the team wants every listing, with a school attached only when its rating is at least 8. Write the query with the rating test in `WHERE` and again in `ON`. Print both row counts. Then print the rows of the version that keeps every listing, ordered by id and school.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
