# Lab 2: From a Query, Into a Table That Refuses

From [Reading and Writing Data - Including From a Query](https://themadsaiyantist.com/curriculum/m2/s4/l3), Lesson 2.4.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Run `build_listings_db.py` first, so `listings.db` holds the 209 listings.

In `query_lab.py`:

- Write the Downtown listings to `downtown.csv` twice, once with the defaults and once with `index=False`. Print the columns each file reads back with.
- Read, with one query, the number of listings and the average price per neighborhood among listings with at least 4 rooms. Pass the room count through a `?` parameter. Order by the number of listings and then by name. Print the result and its dtypes.
- Finally, append one listing whose room count is 2.5 to `listings`. Catch the refusal and print SQLite's message, then print the row count to show whether anything landed.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
